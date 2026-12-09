from google import genai

# 自动读取刚才终端里的 GEMINI_API_KEY，安全不写死在代码里
client = genai.Client()


def diagnose_speed_signal(summary_text: str) -> str:
    prompt = (
        "你是汽车电子测试工程师。根据以下车速信号统计结果，用简体中文输出一份简短的"
        "《信号一致性与异常诊断简报》（包含可能原因与 2 条排查建议）：\n"
        f"{summary_text}"
    )
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
    )
    return response.text


if __name__ == "__main__":
    # 这里模拟你的 Vehicle Test Lab 统计出的异常摘要
    sample_stats = "总采样点: 12000, 车速信号缺失: 48帧, 最大瞬时加速度跳变: 14.2 m/s^2"
    print(diagnose_speed_signal(sample_stats))
