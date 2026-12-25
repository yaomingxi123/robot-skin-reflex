# 06　从触觉反馈到神经肌骨模型

[总索引](README.md) · [项目结论](../../Research/07-synthesis.md) · [抽查记录](checks.md) · 2026-12-25

## 本组结论

**已有进展**　抓持、跨手纠偏和目标相关反馈证明响应可依任务改变。[R60](06-feedback.md#r60)、[R61](06-feedback.md#r61)、[R64](06-feedback.md#r64) 还显示同样的动作可能由不同机制产生。R72、R73、A06 分别观察手指电刺激、伸手扰动与行走轻触，三类输入需要分开解释。

**可以借用**　用 [R53](06-feedback.md#r53) 的握力负载比、[R58](06-feedback.md#r58) 的肩手同步分析先定义观测，再考虑 [X03](10-assets.md#x03) 或 [X11](10-assets.md#x11)。从被动力学、固定反馈到状态相关和通路模型逐级比较。

**仍缺证据**　至少留出一种未拟合负载或姿态，并测一项独立于轨迹的量。若复杂模型只改善训练轨迹，保留简单模型。

[R53](#r53) · [R54](#r54) · [R55](#r55) · [R56](#r56) · [R57](#r57) · [R58](#r58) · [R59](#r59) · [R60](#r60) · [R61](#r61) · [R62](#r62) · [R63](#r63) · [R64](#r64) · [R72](#r72) · [R73](#r73) · [A06](#a06)

> 原式为节选或同义改写。测量定义、项目建议另标。复现判断只针对指明的环节，“未核到”不等于没有。

## R53

**Signals in tactile afferents from the fingers eliciting adaptive motor responses during precision grip**

Johansson、Westling（1987） · 指端调力 · 摘要或公开说明 · [题录与原文](https://doi.org/10.1007/BF00236210) · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/3582528/)

**问题与目标**　手指微滑怎样引起握持稳定性的快速调整？

**公式与方法 · 按定义换算**　摘要 · ρ=F握/F载，ρ 为握力与负载力比，分子为握紧作用，分母为负载，按同一约定和单位取值。近零负载时该比值不可靠。

**成果与边界**　精细抓持时，从滑移出现到比值改变约 74±9 ms。涉及指尖传入与抓持调节，不能当作肩部社交反应时。

- **数据**　未核到逐次传入放电、握力及载荷同步记录。
- **代码、模型与许可**　未核到原分析模型。
- **复现范围 · 重建**　可借实验或方法，按现有线索不能原样复算主要结论。

**本项目怎么用**　二期优先独立记录输入负载和输出握力，再决定是否用比值。

[回到本组](#本组结论) · [总索引](README.md)

## R54

**A Rapid Tactile-Motor Reflex Automatically Guides Reaching toward Handheld Objects**

Pruszynski、Johansson、Flanagan（2016） · 跨手触觉反馈 · 摘要或公开说明 · [题录与原文](https://doi.org/10.1016/j.cub.2016.01.027) · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/26898466/)

**问题与目标**　一只手接触的对象变化，能否自动指导另一只手纠偏？

**公式与方法 · 原式未核**　摘要 · 通过手持物体把目标变化传到一手，比较另一手的轨迹和响应时间。未核具体起动检测式。

**成果与边界**　手持对象传递的触觉信息可快速引导对侧伸手动作。信息本身指示目标改变，社交轻拍不具有同一语义。

- **数据**　未核到完整跨手同步试次。
- **代码、模型与许可**　未核到实现或计算模型。
- **复现范围 · 重建**　可借实验或方法，按现有线索不能原样复算主要结论。

**本项目怎么用**　把受触部位和响应部位设为两个字段，允许交叉侧和多部位并行。

[回到本组](#本组结论) · [总索引](README.md)

## R55

**Voluntary modification of rapid tactile-motor responses during reaching differs from its visuomotor counterpart**

Reschechtko、Pruszynski（2020） · 指令与早期反应 · 摘要或公开说明 · [题录与原文](https://doi.org/10.1152/jn.00232.2020) · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/32584635/)

**问题与目标**　要求反向修正时，快速触觉和视觉反应能否被同样改变？

**公式与方法 · 原式未核**　摘要 · 比较实际初始纠偏方向、指令目标和早期肌肉活动，未核作者潜伏期估计式。

**成果与边界**　反向指令下触觉条件可以不出现视觉条件中最初的错误运动，但仍有早期肌肉活动。

- **数据**　未核到同步肌电与运动原始集。
- **代码、模型与许可**　未核到可用分析代码。
- **复现范围 · 重建**　可借实验或方法，按现有线索不能原样复算主要结论。

**本项目怎么用**　视频中未出现转向只记“窗口内未观察到”，不推断无神经反应。

[回到本组](#本组结论) · [总索引](README.md)

## R56

**The Temporal Evolution of Feedback Gains Rapidly Update to Task Demands**

Dimitriou、Wolpert、Franklin（2013） · 运动阶段 · 正文选段 · [题录与原文](https://doi.org/10.1523/JNEUROSCI.5669-12.2013) · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/23804109/) · [正文](https://pmc.ncbi.nlm.nih.gov/articles/PMC3724995/)

**问题与目标**　纠偏强度随手的位置变化，还是随剩余任务进度变化？

**公式与方法 · 方法概括或项目改写**　实验 1 与后续目标改变实验 · 施加横向视觉扰动后比较校正力。项目可计算 K=(F右−F左)/(2δ)，F右、F左 是对称扰动下同一窗口的平均有符号力，δ 是单侧位移。该差分是建议，不声称原式。

**成果与边界**　人体视觉反馈增益在动作过程中改变，并随目标需要更新。视觉结果只能支持在触觉场景重新检验。

- **数据**　未核到完整位置和通道力矩阵。
- **代码、模型与许可**　未核到原任务脚本。
- **复现范围 · 重建**　可借实验或方法，按现有线索不能原样复算主要结论。

**本项目怎么用**　设置远近目标，使相近手位置对应不同剩余任务进度，另看阶段是否仍有用。

[回到本组](#本组结论) · [总索引](README.md)

## R57

**Goal-Dependent Modulation of Fast Feedback Responses in Primary Motor Cortex**

Pruszynski、Omrani、Scott（2014） · 神经记录 · 正文选段 · [题录与原文](https://doi.org/10.1523/JNEUROSCI.4520-13.2014) · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/24672006/) · [正文](https://pmc.ncbi.nlm.nih.gov/articles/PMC6608123/)

**问题与目标**　相同机械扰动在不同目标下，初级运动皮层的快速反应会改变吗？

**公式与方法 · 指标、流程或无独立方程**　正文摘要与目标条件 · IN 和 OUT 分别表示扰动把手推向目标、推离目标。比较匹配扰动下的放电及肌电时间过程，未提取神经解码原式。

**成果与边界**　两只猴的记录显示早期目标依赖调节，为任务目标进入快速反馈提供神经证据。

- **数据**　未核到公开的同版神经元、肌电、扰动全套数据。
- **代码、模型与许可**　未核到同版解码模型。
- **复现范围 · 重建**　可借实验或方法，按现有线索不能原样复算主要结论。

**本项目怎么用**　只借匹配输入、改变目标的逻辑。物种和刺激不同，不能将结果作为人的社交机制证据。

[回到本组](#本组结论) · [总索引](README.md)

## R58

**Long-Latency Feedback Coordinates Upper-Limb and Hand Muscles during Object Manipulation Tasks**

Crevecoeur、Thonnard、Lefèvre 等（2016） · 肩手协调 · 正文选段 · [题录与原文](https://doi.org/10.1523/ENEURO.0129-15.2016) · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/27022624/) · [正文](https://pmc.ncbi.nlm.nih.gov/articles/PMC4785384/)

**问题与目标**　握物时上肢受扰，肩和手肌肉的目标相关调节是否依次发生？

**公式与方法 · 按定义换算**　正文分析段 · 按时间点用受试者工作特征曲线区分 IN 与 OUT。曲线下面积 AUC=P(X外>X内)+0.5P(X外=X内) 为等价统计定义，X 是同一时点两条件的肌电样本，方向一致时 0.5 近于不可分。

**成果与边界**　手和肩的目标相关肌电变化都约出现在 60 ms。该终点是两条件活动的分化，不是接触到肉眼可见的转身。

- **数据**　开放正文有波形与方法，未核到所有试次的数值矩阵。
- **代码、模型与许可**　未核到原分析程序或控制器。
- **复现范围 · 重建**　可借实验或方法，按现有线索不能原样复算主要结论。

**本项目怎么用**　按部位保存起点和同步误差，不预设近端一定先动，力与肌电另记。

[回到本组](#本组结论) · [总索引](README.md)

## R59

**Understanding upper-limb movements via neurocomputational models of the sensorimotor system and neurorobotics: where we stand**

Parziale、Marcelli（2024） · 神经机器人学综述 · 综述或理论线索 · [题录与原文](https://doi.org/10.1007/s10462-023-10694-y) · [上肢模型与实体实现](https://link.springer.com/article/10.1007/s10462-023-10694-y)

**问题与目标**　从神经计算到实体机器人，上肢运动模型可以解释什么？

**公式与方法 · 指标、流程或无独立方程**　上肢神经机器人综述 · 将神经子系统、肌肉骨骼与实体任务联系起来，跨论文模型不可合成一条统一公式。

**成果与边界**　提供代表性模型和验证任务的比较，适合区分层级、反馈观测和输出端点。

- **数据**　引用各研究数据，无统一训练集。
- **代码、模型与许可**　模型目录性质，具体实现回到原始论文。
- **复现范围 · 背景**　理论、综述或产品能力说明，无对应的整套复现实验。

**本项目怎么用**　按能独立观测的量决定建模深度。若只有轨迹，先停留在行为预测。

[回到本组](#本组结论) · [总索引](README.md)

## R60

**Predicting Perturbed Human Arm Movements in a Neuro-Musculoskeletal Model to Investigate the Muscular Force Response**

Stollenmaier、Ilg、Haeufle（2020） · 神经肌骨仿真 · 正文选段 · [题录与原文](https://doi.org/10.3389/fbioe.2020.00308) · [正文 §2–3](https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2020.00308/full) · [公开稿 PDF](https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2020.00308/pdf)

**问题与目标**　神经反馈尚未传到时，受扰手臂为什么已经出现力学响应？

**公式与方法 · 原式节选或同义换符号**　正文式 1、4 · uᵢ=clip(uᵢ开+uᵢ闭,0,1)。uᵢ 为肌肉 i 的激励，开为前馈，闭为经过延迟的肌纤维长度、速度误差反馈，clip 将和限制在 0 至 1。

**成果与边界**　肌肉肌腱黏弹性可产生即时机械响应，力矩驱动对照与肌骨模型的早期预测不同。模型内肌力不等于直接测量。

- **数据**　数据声明注明向通讯作者申请，文后有补充材料。
- **代码、模型与许可**　未核到一键训练包，可按方程搭建简化对照。
- **复现范围 · 条件**　关键数据、模型或环境须申请、接受条款或另行取得。

**本项目怎么用**　二期先拟合纯机械或固定增益，再问延迟反馈能否改进留出负载预测。

[回到本组](#本组结论) · [总索引](README.md)

## R61

**Role and modulation of various spinal pathways for human upper limb control in different gravity conditions**

Bruel、Bacha、Boehly 等（2025） · 脊髓与上位调节 · 正文选段 · [题录与原文](https://doi.org/10.1371/journal.pcbi.1012069) · [开放全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11737853/) · [模型仓库](https://github.com/AliceBrue/sc_modulation) · [公开稿 PDF](https://journals.plos.org/ploscompbiol/article/file?id=10.1371/journal.pcbi.1012069&type=printable)

**问题与目标**　同一轨迹适应重力变化，究竟需要改变上位驱动，还是调节脊髓连接？

**公式与方法 · 原式节选或同义换符号**　正文式 3、4 · 一组上位命令 c(t)=a sin(2πft+φ)+d，t 是时间，a、f、φ、d 分别为幅值、频率、相位和偏置，屈伸组分设。Ib 力反馈 r=Fₘ/Fₘₐₓ，分子为肌力，分母为该肌最大等长力。

**成果与边界**　部分重力变化下，两类调节都能逼近目标。相似的运动轨迹不足以唯一识别内部通路。

- **数据**　[X03](10-assets.md#x03) 可见目标位置、肌电样例及 OpenSim 文件，未核到数据再利用许可。
- **代码、模型与许可**　有仿真、优化及分析代码，依赖 FARMS、OpenSim 等，未运行。
- **复现范围 · 部分**　有可用的部分材料。完整实验仍缺适配、授权、日志或权重。

**本项目怎么用**　选用未参与拟合的力、肌电或新负载，比较两种机制能否被区分。

[回到本组](#本组结论) · [总索引](README.md)

## R62

**Closed-loop coupling of both physiological spindle model and spinal pathways for sensorimotor control of human center-out reaching**

Chacon、Wochner、Hammer 等（2025） · 肌梭反馈 · 正文选段 · [题录与原文](https://doi.org/10.3389/fncom.2025.1575630) · [正文 §5](https://doi.org/10.3389/fncom.2025.1575630) · [公开稿 PDF](https://www.frontiersin.org/journals/computational-neuroscience/articles/10.3389/fncom.2025.1575630/pdf) · [专用模型](https://doi.org/10.18419/DARUS-4765)

**问题与目标**　把生理肌梭和脊髓回路闭合，伸手抗负载表现是否改善？

**公式与方法 · 原式节选或同义换符号**　正文式 1–3 · 脉冲间 u(t)=u旧 exp[−(t−t旧)/τ]，u 是纤维刺激，t旧 为上次更新时间，τ 为时间常数。两个坐标的绝对误差均小于 0.05 m 时用平面终点平方误差，更远时用沿途位置误差和。

**成果与边界**　与简化脊髓网络比较，引入本体反馈的模型在所测负载变化中可到达更多目标。

- **数据**　[X11](10-assets.md#x11) 发布论文专用 arm26 版本，按数据条款取用。
- **代码、模型与许可**　含仿真文件和脚本，需 demoa、肌梭模块与 NEST 环境。
- **复现范围 · 条件**　关键数据、模型或环境须申请、接受条款或另行取得。

**本项目怎么用**　适合二期检验反馈通路。肌梭对应肌肉长度相关反馈，不可直接接入皮肤压力原值。

[回到本组](#本组结论) · [总索引](README.md)

## R63

**The roles of internal dynamics and proprioceptive feedback in motor cortex during movement execution**

Jiang、Bu、Zheng 等（2025） · 循环网络 · 摘要或公开说明 · [题录与原文](https://doi.org/10.1016/j.neucom.2025.129551) · [论文摘要](https://www.sciencedirect.com/science/article/abs/pii/S0925231225002231)

**问题与目标**　运动皮层样活动有多少来自循环网络内部，又有多少来自手臂本体回传？

**公式与方法 · 原式未核**　摘要 · 虚拟手臂与循环网络闭环，分别扰动内部动力学与感觉反馈，原状态更新公式待核。

**成果与边界**　两类信息都影响网络与运动皮层数据的相似程度。网络响应相似不证明唯一生理来源。

- **数据**　未核到可直接配对的全部神经与模拟运动数据。
- **代码、模型与许可**　未核到训练权重或原训练脚本。
- **复现范围 · 重建**　可借实验或方法，按现有线索不能原样复算主要结论。

**本项目怎么用**　同容量比较完整反馈、固定反馈、打乱时间的反馈，分别报轨迹和力误差。

[回到本组](#本组结论) · [总索引](README.md)

## R64

**Purely Mechanical Muscle Length Feedback Enables Embodied Reflexive Control in Musculoskeletal Robots**

Koseki、Hayashibe、Owaki（2026） · 机械反例 · 摘要或公开说明 · [题录与原文](https://doi.org/10.1002/aisy.70590) · [正文 §3](https://advanced.onlinelibrary.wiley.com/doi/10.1002/aisy.70590)

**问题与目标**　没有电子控制器，机械结构自身能否产生长度反射样动作？

**公式与方法 · 方法概括或项目改写**　摘要及正文机制描述 · 以长度越界驱动收缩，功能简写 I=1[ℓ>ℓ₀]，ℓ 是当前长度，ℓ₀ 是机械触发阈值，I 只表示触发，不是连续输出力。

**成果与边界**　机械式反馈模块能产生反射样行为。快速或相似的运动表现不能单独证明神经计算在起作用。

- **数据**　Wiley 注明可合理请求数据，有补充演示。
- **代码、模型与许可**　未核到完整可加工件及参数包，需要机械本体。
- **复现范围 · 条件**　关键数据、模型或环境须申请、接受条款或另行取得。

**本项目怎么用**　加入纯被动或机械阈值模型，识别神经模型是否提供额外预测能力。

[回到本组](#本组结论) · [总索引](README.md)

## R72

**Location-specific and task-dependent modulation of cutaneous reflexes in intrinsic human hand muscles**

Nakajima 等（2006） · Clinical Neurophysiology · 摘要 · [题录与原文](https://doi.org/10.1016/j.clinph.2005.09.017) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/16376142/)

**问题与目标**　手内肌的皮肤反射如何随刺激手指与当前手部任务改变？

**公式与方法 · 指标、流程或无独立方程**　13 人接受非伤害性手指电刺激。对照单肌等长收缩与复合手部任务，E2 指第二个兴奋成分，峰潜伏期约为 60–90 毫秒。

**成果与边界**　在复合任务中，刺激拇指或食指引出的外展小指肌 E2 比单独外展小指时更强。不能据此规定机械轻拍反应时。

- **数据**　本轮未确认公开原始试次。
- **代码、模型与许可**　未核到完整实现与权重，复用前查作者条款。
- **复现范围 · 重建**　可借实验或方法，按现有线索不能原样复算主要结论。

**本项目怎么用**　把部位、基线肌活动与任务分别记录。和 R58 对读，区分皮肤电刺激与机械扰动。

[回到本组](#本组结论) · [总索引](README.md)

## R73

**Integration of proprioceptive and visual feedback during online control of reaching**

Kasuga 等（2022） · Journal of Neurophysiology · 摘要与数据目录 · [题录与原文](https://doi.org/10.1152/jn.00639.2020) · [论文全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC8794063/) · [Dryad 数据](https://doi.org/10.5061/dryad.b2rbnzsdf)

**问题与目标**　在线伸手纠偏时，视觉反馈如何改变机械扰动引起的肌肉响应？

**公式与方法 · 原式未核**　比较机械、视觉和方向冲突条件。分析响应幅度及方差，并对照动态贝叶斯整合模型。方程待正文核查。

**成果与边界**　实验一加入视觉没有显著增大肌肉响应幅度，但降低了方差。实验二两种扰动方向冲突时，视觉作用更明显。

- **数据**　X13 对应 2021 年发布的两组实验数据。论文按 2022 卷期登记。
- **代码、模型与许可**　可定位分析代码和实验一模型，需核对 MATLAB 环境。
- **复现范围 · 条件**　关键数据、模型或环境须申请、接受条款或另行取得。

**本项目怎么用**　用 X13 检查时序对齐、跨试次变异及感觉冲突。不能将外骨骼扰动视作轻拍标签。

[回到本组](#本组结论) · [总索引](README.md)

## A06

**Effects of passive interpersonal light touch during walking on postural control responses: An exploratory study**

Mitsutake 等（2023） · Human Movement Science · 摘要 · [题录与原文](https://doi.org/10.1016/j.humov.2022.103051) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/36587434/)

**问题与目标**　被动接受腰部轻触是否影响人的步态稳定性？

**公式与方法 · 指标、流程或无独立方程**　14 人比较无接触与腰椎第三节处的指尖轻触，记录接触力、步速与身体摆动等。

**成果与边界**　轻触条件下步速增加、颈部摆动减小。持续接触引起的姿势调整与短促提醒有别。

- **数据**　本轮未确认公开原始试次。
- **代码、模型与许可**　未核到完整实现与权重，复用前查作者条款。
- **复现范围 · 重建**　可借实验或方法，按现有线索不能原样复算主要结论。

**本项目怎么用**　解释行进中身体变化时，分开重心调整和主动社会回应。

[回到本组](#本组结论) · [总索引](README.md)
