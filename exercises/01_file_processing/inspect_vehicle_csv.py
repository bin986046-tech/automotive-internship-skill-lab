import csv
from pathlib import Path  # 修复 NameError：导入 Path 处理文件路径
from google import genai
from google.genai import errors

client = genai.Client()


def create_mock_csv(csv_path: Path) -> None:
    """生成模拟车速日志（50Hz采样，正常间隔0.02s），埋入丢帧和速度毛刺"""
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    rows = [
        ["time_s", "vehicle_speed_kmh"],
        [0.00, 60.0],
        [0.02, 60.2],
        [0.04, 60.5],
        [0.24, 61.0],  # 丢帧异常：间隔 0.20s（丢 9 帧）
        [0.26, 61.2],
        [0.28, 98.0],  # 物理异常：0.02s 飙升至 98 km/h
        [0.30, 61.6],
    ]
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)


def analyze_speed_csv(csv_path: Path) -> dict:
    """用总线周期与物理加速度约束扫描异常"""
    with open(csv_path, "r", encoding="utf-8") as f:
        data = [(float(r["time_s"]), float(r["vehicle_speed_kmh"])) for r in csv.DictReader(f)]

    missing_events, spike_events = [], []
    expected_dt = 0.02

    for i in range(1, len(data)):
        t_prev, v_prev = data[i - 1]
        t_curr, v_curr = data[i]
        dt = round(t_curr - t_prev, 4)

        if dt > expected_dt * 1.5:
            lost_frames = int(round(dt / expected_dt)) - 1
            missing_events.append(f"t={t_prev}s->{t_curr}s (约丢 {lost_frames} 帧)")

        accel = abs(((v_curr - v_prev) / 3.6) / dt) if dt > 0 else 0
        if accel > 10.0:
            spike_events.append(
                f"t={t_curr}s 车速从 {v_prev} 跳变至 {v_curr} km/h (等效加速度 {accel:.1f} m/s²)"
            )

    return {
        "file_name": csv_path.name,
        "total_rows": len(data),
        "missing_events": missing_events,
        "spike_events": spike_events,
    }


def generate_ai_report(metrics: dict, report_dir: Path) -> Path:
    """调用 Gemini 生成工程诊断简报，遇到 503 自动切换备用模型"""
    report_dir.mkdir(parents=True, exist_ok=True)
    report_path = report_dir / f"VTL01_诊断简报_{Path(metrics['file_name']).stem}.md"

    prompt = f"""
你是汽车电子测试工程师。请根据以下车速信号异常统计，输出结构化的《信号一致性与异常诊断简报》（Markdown 格式），包含结论摘要、原因分析及 2 条排查建议：
- 数据文件：{metrics['file_name']}
- 有效采样点数：{metrics['total_rows']}
- 周期丢帧异常：{metrics['missing_events'] or '无'}
- 物理加速度跳变异常：{metrics['spike_events'] or '无'}
"""

    candidate_models = ["gemini-3.8-flash", "gemini-4-hydrogen", "gemini-4-carbon"]
    last_error = None

    for model_name in candidate_models:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
            )
            with open(report_path, "w", encoding="utf-8") as f:
                f.write(response.text)
            print(f"ℹ️ 本次使用模型：{model_name}")
            return report_path
        except errors.ServerError as e:
            print(f"⚠️ {model_name} 当前服务器繁忙 (503)，正在自动切换备用模型...")
            last_error = e

    raise RuntimeError(f"所有备用模型均暂时繁忙，请稍后再试：{last_error}")


if __name__ == "__main__":
    base_dir = Path(r"E:\vehicle\shixi")
    sample_csv = base_dir / "data" / "sample_speed_log.csv"
    reports_folder = base_dir / "reports"

    create_mock_csv(sample_csv)
    result = analyze_speed_csv(sample_csv)

    if result["missing_events"] or result["spike_events"]:
        saved_file = generate_ai_report(result, reports_folder)
        print(f"✅ 检测到信号异常，诊断简报已自动生成：{saved_file}")
    else:
        print("✅ 信号一致性良好，未触发异常报告。")
