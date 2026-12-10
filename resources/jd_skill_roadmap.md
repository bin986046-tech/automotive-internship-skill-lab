# 实习 JD 逆推训练路线｜2026-12-11

此文件是训练标准，不是已掌握技能清单。保留现有六个 exercises 模块，不覆盖任何练习代码。优先汽车电子测试、数据验证和自动化测试，兼顾机器人测试。先基础技能验收，后组合作品；不新增大型成品项目。

## 招聘样本与筛选

- 小米低压系统测试开发 A00537：北京，本科，5天/周，3个月，页面截止2027-03-05。测试脚本、问题排查、电子基础及仪器；模块化、Linux、Pandas、NumPy、HIL、SQL等为特定方向优先项。需HR确认2029届。https://www.shixiseng.com/intern/inn_gjfangghwh6a?pcm=pc_SearchList
- 北京人形机器人创新中心具身数据平台测试：北京，11月4日发布，本科，Python基础优先，数据质检、功能边界测试、缺陷复现、回归、文档；实习周期、2029届、当前招聘状态待核实。https://jobs.ivyea.com/jobs/19768
- 汽车之家数据分析：北京，12月2日更新，本科，4天/周以上、3个月以上；SQL、Excel为核心，Python优先；偏业务分析，专业匹配需确认。https://www.ruyuejian.com/job/205c6b1a-4888-4261-ac4d-78c2bf2b3d9e
- 经纬恒润自动驾驶数据分析：北京，本科，3天/周，3个月；Python、CAN、数据分析、MIL/SIL/HIL；页面明确已结束，仅作能力参考。https://www.nowcoder.com/jobs/detail/333750
- 宝马车辆验证与数据分析：6个月全职、工作英语流利，时间与能力要求较高，暂作参考。https://www.shixiseng.com/intern/inn_cm4zah58ypar?pcm=pc_SearchList
- 理想电源管理测试开发：北京，要求研究生及以上，排除近期投递，参考ECU测试流程与脚本要求。https://offerseek.ai/jobs/207147
- 小米仿真测试开发：2027届，排除近期投递，参考脚本、仿真指标和报告。https://jinliqiuzhi.com/jobs/935901.html

本科不等于接受大二/2029届；岗位发布或截止日期也不等于仍在招。上述为公开JD样本，不保证录用或投递资格。

## 训练队列（建议验收标准，非企业官方考核线）

|任务|优先级|独立验收标准|位置|
|---|---|---|---|
|T0 现有成果核对|立即|检查git status、diff、历史；备份后确认CSV统计代码是否恢复；在新路径可运行，不覆盖AI诊断文件|01|
|T1 数据读取与分组|P0|从相对路径读CSV；按series_id统计总数、车速及转向字段空字符串数和比例；组总数及缺失数汇总与全局统计一致；空文件/缺列有明确提示|01|
|T2 Pandas数据质检|P0|独立使用read_csv、isna、to_numeric、groupby、agg、duplicated；区别缺失、非法数字、无穷值、真实零值；保留原始数据；记录处理前后行数和规则|02|
|T3 测试用例设计|P0|给一项明确功能需求，写正常、边界、异常、空输入用例，包含输入/期望/实际/结果，至少10个有意义用例；不能把被测程序输出当期望值|05|
|T4 Python模块及异常处理|P0|把已完成逻辑封装为函数；能解释参数、返回值、异常、路径及日志；能改需求、独立定位报错；处理文件不存在、缺列、非法值|01/05|
|T5 pytest自动化验证|P0|至少10个有效断言，含参数化、临时测试文件；人为引入一个缺陷确认测试失败，修复后回归通过；给出测试结果与复现步骤|05|
|T6 数据分析与图表|P0|按采集序列与时间分析缺失；用NumPy/Pandas统计均值、极值、分位数、时间差；绘制带单位（单位未知则注明）的信号或缺失分布；不把缺失直接归因于硬件|03/04|
|T7 工程协作|P0并行|独立使用git status/diff/add/commit/push，分支与回退概念；终端执行脚本，虚拟环境和依赖记录；README包含运行方式和数据来源；缺陷报告含环境、复现步骤、期望、实际、证据|各模块|
|T8 CAN/DBC|P1|解释ID、DLC、信号、字节序、比例和偏移；使用公开示例DBC完成已知数值编码/解码交叉检查；用python-can同进程虚拟总线收发并验证超时/未知ID；不宣称实车或HIL|06|
|T9 ECU/电子与HIL基础|P1|解释ECU输入输出、传感器/执行器、供电/接地、CAN信号；能区分MIL/SIL/HIL及开闭环；有实验设备时在指导下掌握万用表/示波器安全基本操作|resources|
|T10 SQL/Excel|P1按岗位|SQL SELECT/WHERE/GROUP BY/JOIN，Excel筛选/透视表/查找；用同一数据核对分组指标|03|
|T11 岗位专项|P2|按具体JD再选CAPL、CANoe、TSMaster、MATLAB/Simulink、C语言、Linux深入、UDS、三电/机器人知识；无设备/许可不写成实操经验|resources|

P0顺序：T0→T1→T2→T3→T4→T5→T6；T7贯穿。T8随后。已有技能先复测，不从零重复。建议每周8—10小时，每次单技能，6—8周形成基础证据；时间仅估计。T1–T5能独立完成、可展示代码和测试记录后即可尝试基础岗位投递，不保证面试通过。HIL、台架及真实硬件不能被离线模拟代替。

## 开源材料（只取一个小模块，不抄项目）

- 现有telemetry.csv：优先复用；核对data/README中的公开来源、许可、字段单位和采样方式。历史运行结果：58862记录、33个不同series_id、velocity空字符串19967、steering空字符串31787；需要重新复现。series_id按采集序列处理；缺失可能由异步采样、合并策略或真实数据缺失造成，未经证据不能判为故障。
- Pandas官方入门：仅表格读写、筛选、汇总统计、时间序列相关教程：https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html
- pytest参数化与fixture：https://docs.pytest.org/en/stable/how-to/parametrize.html ，https://docs.pytest.org/en/stable/how-to/fixtures.html
- CAN虚拟总线：https://python-can.readthedocs.io/en/stable/interfaces/virtual.html
- cantools官方README及公开示例DBC：https://github.com/cantools/cantools （只运行编码/解码示例，再独立修改和验证，不复制整个库）
- 仅复杂实操需要视频时，先核实具体章节及演示范围。基础语法由导师直接讲。

## 面试训练与AI约束

真实面经参考：2026-10-27/29寅家电子科技车载软件测试（求职者自述，非官方题库，且非实习原题）：用例设计方法、缺陷报告信息、回归测试、需求歧义、如何发现AI生成用例错误、自动化脚本失败排查、Linux命令等。https://api-cdn.nowcoder.com/feed/main/detail/51810f1599744ddc809a075bb2032e24?sourceSSR=subject

每次训练：真实JD来源 → 必要知识与最小示例 → 独立任务 → 运行/验收证据 → 1-2道面试追问 → Git提交。标记【直接复制】【亲自敲】【自己修改/补全】【只观察】。面试题区分真实面经、JD考点、自拟场景。基础概念不强制课程；复杂实操才推荐准确章节。用户能读代码、执行命令、改需求、发现AI错误、用测试证据验证，才算通过。Codex可做只读审查、辅助定位、提出测试建议；未经明确同意不覆盖或改写已完成训练代码，不提交密钥、个人信息和原始数据。未验收技能不得写成已掌握。公开仓库不记录个人敏感信息。

## 进度记录模板

任务编号 / JD来源 / 本次目标 / 独立操作证据 / 测试输入与预期结果 / 实际结果 / 错误及修复 / 面试回答与不足 / 通过或待补强 / Git提交号。
