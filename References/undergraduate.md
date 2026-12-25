# 三　大创立项与第一模块

[四部分目录](README.md) · [一　领域题录](reading-list.md) · [二　信息提取](Evidence/README.md) · [三　大创](undergraduate.md) · [四　长期](long-term.md)

大创以第一模块可独立验收为目标。先查清触后反应已有先例、可测的人体行为以及能否取得数据。以手臂受触、持物与原任务保持为候选主线，拍肩社交是补充情境。具体实验尚未定案。

**选入 46 条学术记录、12 项资源。** 先按当前用途分档，再按第一、二部分的模块与条目顺序排列。编号打开提取卡，题名打开来源。末列对应另一份清单中的优先级，空缺表示未选入。资源单列，不增加论文数。

**[P0 · 核心精读](#p0)**　9 条学术记录、1 项资源。开题前优先精读，核查最接近的实现和关键人体证据，并确认可行性。

**[P1 · 方法与证据](#p1)**　16 条学术记录、4 项资源。写研究现状、确定对照和评价方法时使用。

**[P2 · 按需查阅](#p2)**　21 条学术记录、7 项资源。随硬件、情境和方法选择查阅。无需为开题逐篇复现。

## P0

**核心精读**　开题前优先精读，核查最接近的实现和关键人体证据，并确认可行性。

| 模块 | 编号 | 题名与出处 | 本档阅读重点 | 长期 |
|---|---|---|---|---|
| 01 受触与控制 | [R01](Evidence/01-response.md#r01) | [Design and Human Evaluation of Tactile Withdrawal Reflexes for a Skin-Covered Robot Arm](https://arxiv.org/abs/2607.22249) | 加入固定缩臂对照，检查拟人评分与实际退让是否一致。 | P2 |
| 01 受触与控制 | [R02](Evidence/01-response.md#r02) | [Temporally Decoupled Touch-Responsive Humanoid Interaction with Interruptible Motion Execution](https://tmjeong1103.github.io/TRHI/) | 核对中断、保持与改向的判据，区分预设转移正确率和真人一致性。 | P2 |
| 01 受触与控制 | [R03](Evidence/01-response.md#r03) | [ReflexArc: Bottom-Up Integration of Instantaneous Tactile Reflexes into Whole-Body Humanoid Control](https://arxiv.org/abs/2611.04424) | 核对反射怎样与全身策略协调，以及峰值力与冲量能证明什么。 | P0 |
| 01 受触与控制 | [R71](Evidence/01-response.md#r71) | [A Bio-Plausible Approach to Realizing Heat-Evoked Nociceptive Withdrawal Reflex on the Upper Limb of a Humanoid Robot](https://doi.org/10.1109/LRA.2023.3268624) | 查清脉冲回撤已经实现的功能，限定大创能主张的类脑创新。 | P0 |
| 04 反射理论 | [R33](Evidence/04-principles.md#r33) | [Withdrawal reflexes in the upper limb adapt to arm posture and stimulus location](https://doi.org/10.1002/mus.23987) | 确定要保留的姿态和受刺激位置，注意原实验的刺激与测力条件。 | P1 |
| 05 行为与评价 | [R42](Evidence/05-human.md#r42) | [Effects of Robot’s Awareness and its Subtle Reactions Toward People’s Perceived Feelings in Touch Interaction](https://doi.org/10.20965/jrm.2020.p0043) | 说明触前觉察为何需要控制，区分拟人感与偏好。 | P2 |
| 06 神经与肌骨 | [R58](Evidence/06-feedback.md#r58) | [Long-Latency Feedback Coordinates Upper-Limb and Hand Muscles during Object Manipulation Tasks](https://doi.org/10.1523/ENEURO.0129-15.2016) | 确定持物时手臂与手部需要同步观察的量。 | P0 |
| 06 神经与肌骨 | [R72](Evidence/06-feedback.md#r72) | [Location-specific and task-dependent modulation of cutaneous reflexes in intrinsic human hand muscles](https://doi.org/10.1016/j.clinph.2005.09.017) | 核查部位和手部任务如何共同影响响应，说明跨刺激推广的限制。 | P0 |
| 06 神经与肌骨 | [R73](Evidence/06-feedback.md#r73) | [Integration of proprioceptive and visual feedback during online control of reaching](https://doi.org/10.1152/jn.00639.2020) | 从公开数据倒查可用的运动与肌电变量，为预实验选依据。 | P1 |
| 10 配套资源 | [X13](Evidence/10-assets.md#x13) | [Dryad · Kasuga 在线伸手运动学与肌电](https://doi.org/10.5061/dryad.b2rbnzsdf) | 核查 R73 两组数据与分析脚本能否支持前期可行性展示。 | P1 |

[返回四部分目录](README.md) · [P0](#p0) · [P1](#p1) · [P2](#p2)

## P1

**方法与证据**　写研究现状、确定对照和评价方法时使用。

| 模块 | 编号 | 题名与出处 | 本档阅读重点 | 长期 |
|---|---|---|---|---|
| 01 受触与控制 | [R05](Evidence/01-response.md#r05) | [Embodied sensorimotor integration for whole-arm tactile sensing and adaptive robotic manipulation](https://doi.org/10.1038/s44460-026-00097-1) | 参考整臂感知与本体信息的融合，确定输入通道。 | — |
| 01 受触与控制 | [R06](Evidence/01-response.md#r06) | [A tactile reflex arc for physical human–robot interaction](https://doi.org/10.1016/j.mechatronics.2025.103307) | 用接触力驱动的传统控制作为回撤基线。 | P1 |
| 01 受触与控制 | [A07](Evidence/01-response.md#a07) | [Uni-VLaT: Whole-Body Tactile Adaptation of VLA Policies for Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.35450) | 划清触觉提高任务成功率和接近真人反应之间的区别。 | P2 |
| 02 感知输入 | [R13](Evidence/02-sensing.md#r13) | [A Comprehensive Realization of Robot Skin: Sensors, Sensing, Control, and Applications](https://doi.org/10.1109/JPROC.2019.2933348) | 在背景中交代感知、映射与控制的既有分工。 | — |
| 03 动作与执行 | [R20](Evidence/03-motion.md#r20) | [Automatic recognition of touch gestures in the corpus of social touch](https://doi.org/10.1007/s12193-016-0232-9) | 设计接触起止与时序特征，区分手势分类和反应预测。 | — |
| 03 动作与执行 | [R21](Evidence/03-motion.md#r21) | [Mapping Embodied Affective Touch Strategies on a Humanoid Robot](https://arxiv.org/abs/2605.11825) | 借用重复测量统计方法，保留个体差异。 | — |
| 03 动作与执行 | [R23](Evidence/03-motion.md#r23) | [Measurement Instruments for the Anthropomorphism, Animacy, Likeability, Perceived Intelligence, and Perceived Safety of Robots](https://doi.org/10.1007/s12369-008-0001-3) | 把拟人性、喜爱度与主观安全感分别评价。 | — |
| 04 反射理论 | [R31](Evidence/04-principles.md#r31) | [Optimal feedback control as a theory of motor coordination](https://doi.org/10.1038/nn963) | 用任务代价说明为什么持物时不能只优化退让距离。 | P0 |
| 04 反射理论 | [R32](Evidence/04-principles.md#r32) | [Optimal feedback control and the long-latency stretch response](https://doi.org/10.1007/s00221-012-3041-8) | 解释快速反馈受目标影响的理论依据。 | P0 |
| 05 行为与评价 | [R43](Evidence/05-human.md#r43) | [From When to When: Evaluating Naturalness of Reaction Time via Viewing Turn around Behaviors](https://doi.org/10.3390/app112311424) | 将启动前等待时间和动作本身用时分开。 | — |
| 05 行为与评价 | [R44](Evidence/05-human.md#r44) | [Tactile engagement of prospective next speakers in Indonesian multiparty conversations](https://doi.org/10.1017/S0047404523000441) | 从自然对话记录提取触碰与定向的先后顺序。 | — |
| 05 行为与评价 | [R51](Evidence/05-human.md#r51) | [The GENEA Challenge 2022: A large evaluation of data-driven co-speech gesture generation](https://doi.org/10.1145/3536221.3558058) | 借用匹配与错配对照，控制动作素材质量。 | P2 |
| 06 神经与肌骨 | [R53](Evidence/06-feedback.md#r53) | [Signals in tactile afferents from the fingers eliciting adaptive motor responses during precision grip](https://doi.org/10.1007/BF00236210) | 确认要不要独立记录负载与握力。 | P1 |
| 06 神经与肌骨 | [R56](Evidence/06-feedback.md#r56) | [The Temporal Evolution of Feedback Gains Rapidly Update to Task Demands](https://doi.org/10.1523/JNEUROSCI.5669-12.2013) | 研究反馈变化时区分任务进度与手所在的位置。 | P1 |
| 07 规律迁移 | [R68](Evidence/07-transfer.md#r68) | [Neuromorphic Model of Reflex for Realtime Human-Like Compliant Control of Prosthetic Hand](https://doi.org/10.1007/s10439-020-02596-9) | 查清假手从自由运动转到接触时已有的类脑控制方法。 | P0 |
| 07 规律迁移 | [R69](Evidence/07-transfer.md#r69) | [A human-inspired object handover controller](https://doi.org/10.1177/0278364913488806) | 从人体规律到机器人控制再到偏好评价已有实例，避免泛称首创。 | P2 |
| 09 代码 | [G04](Evidence/09-repos.md#g04) | [unitreerobotics/unitree_ros](https://github.com/unitreerobotics/unitree_ros/tree/743b282fe037feace1e4a4b7e3439fbbdb16c4b6) | 对照公开关节定义确认平台可执行的动作。 | — |
| 10 配套资源 | [X04](Evidence/10-assets.md#x04) | [Nociceptive-Reflexes · 问卷与反射代码](https://github.com/Humanoids-CTU/Nociceptive-Reflexes/tree/9b386ba9396f55048ced2fa077f87a71441f9b4c) | 若需解释偏好票数，回到问卷核查顺序编码。 | — |
| 10 配套资源 | [X07](Evidence/10-assets.md#x07) | [CoST · 假臂压力原始数据](https://doi.org/10.4121/uuid:5ef62345-3b3e-479c-8e1d-c922748c9b29) | 无本地皮肤数据时，先用公开压力帧核查信号处理。 | — |
| 10 配套资源 | [X14](Evidence/10-assets.md#x14) | [Hugging Face · Uni-VLaT 机器人示范](https://huggingface.co/datasets/landauros/Uni-VLaT) | 检查机器人示范的时间与坐标字段，识别人体配对数据的缺口。 | P2 |

[返回四部分目录](README.md) · [P0](#p0) · [P1](#p1) · [P2](#p2)

## P2

**按需查阅**　随硬件、情境和方法选择查阅。无需为开题逐篇复现。

| 模块 | 编号 | 题名与出处 | 本档阅读重点 | 长期 |
|---|---|---|---|---|
| 01 受触与控制 | [R04](Evidence/01-response.md#r04) | [HARMONIOUS—Human-Like Reactive Motion Control and Multimodal Perception for Humanoid Robots](https://doi.org/10.1109/TRO.2024.3502216) | 若引入接近线索，查视觉与触觉约束的协调。 | P2 |
| 01 受触与控制 | [R07](Evidence/01-response.md#r07) | [Hey, Robot! An Investigation of Getting Robot’s Attention Through Touch](https://doi.org/10.1007/978-3-031-24667-8_35) | 若保留引起注意的情境，查方向偏好及票数限制。 | — |
| 01 受触与控制 | [R08](Evidence/01-response.md#r08) | [In the Arms of a Robot: Designing Autonomous Hugging Robots with Intra-Hug Gestures](https://doi.org/10.1145/3526110) | 若采用随机回应，查已有拥抱概率策略。 | — |
| 01 受触与控制 | [A08](Evidence/01-response.md#a08) | [Creating an Affective Robot That Feels Both Touch and Emotion](https://doi.org/10.1109/TAFFC.2025.3647658) | 若考虑重复触碰，查内部情绪状态的先例。 | P2 |
| 02 感知输入 | [R10](Evidence/02-sensing.md#r10) | [A Flexible and Robust Large Scale Capacitive Tactile System for Robots](https://doi.org/10.1109/JSEN.2013.2258149) | 实机出现漂移时复查校准步骤。 | — |
| 02 感知输入 | [R18](Evidence/02-sensing.md#r18) | [Intrinsic sense of touch for intuitive physical human-robot interaction](https://doi.org/10.1126/scirobotics.adn4008) | 无法接入皮肤时，评估本体力矩的替代条件。 | P2 |
| 03 动作与执行 | [R24](Evidence/03-motion.md#r24) | [Inter-X: Towards Versatile Human-Human Interaction Analysis](https://doi.org/10.1109/CVPR52733.2024.02101) | 需要双人动作片段时，查发起者与回应者标记。 | — |
| 03 动作与执行 | [R25](Evidence/03-motion.md#r25) | [Social Humanoid: Socially Responsive Human-Humanoid Interaction](https://arxiv.org/abs/2611.08407) | 需要对照视觉条件下的全身实时回应时引用。 | — |
| 03 动作与执行 | [R26](Evidence/03-motion.md#r26) | [SONIC: Supersizing motion tracking for natural humanoid whole-body control](https://doi.org/10.1126/scirobotics.aed4592) | 采用动作跟踪器时核对前瞻与延迟。 | — |
| 03 动作与执行 | [R28](Evidence/03-motion.md#r28) | [ThorArena: Benchmarking Humanoid Physical Interaction with Human Motion-Force Demonstrations](https://arxiv.org/abs/2607.06052) | 加入手持负载后检查跟踪指标是否仍然适用。 | P2 |
| 03 动作与执行 | [A05](Evidence/03-motion.md#a05) | [Autonomous Learning of Page Flipping Movements via Tactile Feedback](https://doi.org/10.1109/TRO.2022.3168731) | 选翻书任务时定义原动作是否成功完成。 | — |
| 05 行为与评价 | [R41](Evidence/05-human.md#r41) | [Subtle Reaction and Response Time Effects in Human-Robot Touch Interaction](https://doi.org/10.1007/978-3-319-70022-9_24) | 拍肩演示需要微反应时，对照等待时长。 | — |
| 05 行为与评价 | [R46](Evidence/05-human.md#r46) | [Electrophysiological activity underlying motor inhibition facilitated by touch](https://doi.org/10.1093/cercor/bhaf009) | 研究停手时标明停止信号任务与自发停止的差别。 | P2 |
| 05 行为与评价 | [R47](Evidence/05-human.md#r47) | [Touch-Related Electrophysiology Activity Promotes Human Movements Initiation](https://doi.org/10.1109/TNSRE.2026.3710353) | 分析启动时延时核对是否存在预定指令。 | P2 |
| 05 行为与评价 | [R48](Evidence/05-human.md#r48) | [Recovering From Interruptions: Implications for Driver Distraction Research](https://doi.org/10.1518/hfes.46.4.650.56816) | 研究恢复原任务时选取恢复代价指标。 | — |
| 05 行为与评价 | [R49](Evidence/05-human.md#r49) | [ReGenNet: Towards Human Action-Reaction Synthesis](https://doi.org/10.1109/CVPR52733.2024.00173) | 考虑生成式基线时核对可见的发起者动作。 | — |
| 05 行为与评价 | [R50](Evidence/05-human.md#r50) | [Interactive Humanoid: Online Full Body Human Motion Reaction Synthesis with Social Affordance Forecasting and Canonicalization](https://doi.org/10.1109/3DV66043.2025.00136) | 研究带物体的回应时核查在线输入范围。 | — |
| 06 神经与肌骨 | [R60](Evidence/06-feedback.md#r60) | [Predicting Perturbed Human Arm Movements in a Neuro-Musculoskeletal Model to Investigate the Muscular Force Response](https://doi.org/10.3389/fbioe.2020.00308) | 分析早期运动时排除被动力学解释。 | P0 |
| 07 规律迁移 | [R65](Evidence/07-transfer.md#r65) | [Guidelines for Robot-to-Human Handshake From the Movement Nuances in Human-to-Human Handshake](https://doi.org/10.3389/frobt.2022.758519) | 需要分段时参考握手动作的物理事件。 | P2 |
| 07 规律迁移 | [R67](Evidence/07-transfer.md#r67) | [Grip-force modulation in human-to-human object handovers: effects of sensory and kinematic manipulations](https://doi.org/10.1038/s41598-020-79129-w) | 做交接时检查握力变化是否受对方速度影响。 | P1 |
| 07 规律迁移 | [R70](Evidence/07-transfer.md#r70) | [服务机器人的触觉手势识别](https://doi.org/10.13973/j.cnki.robot.210045) | 写国内触觉识别现状时比较跨人与被试内结果。 | — |
| 08 企业 | [E01](Evidence/08-industry.md#e01) | [傅利叶 FOURIER · GR-3](https://fftai.com/en/grx/gr3) | 需要国内社交触觉产品实例时引用，注明企业自述。 | — |
| 08 企业 | [E03](Evidence/08-industry.md#e03) | [宇树 Unitree · G1](https://www.unitree.com/mobile/g1/) | 选用 G1 时核对具体型号与开发接口。 | — |
| 09 代码 | [G02](Evidence/09-repos.md#g02) | [empriselab/CushSense](https://github.com/empriselab/CushSense/tree/f189f77dc55b8b1ae1d677506ff52c204489f2be) | 若自有传感器通道不一致，查标定例程。 | — |
| 09 代码 | [G05](Evidence/09-repos.md#g05) | [NVlabs/GR00T-WholeBodyControl](https://github.com/NVlabs/GR00T-WholeBodyControl/tree/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda) | 若采用 SONIC，核实权重和控制依赖。 | — |
| 09 代码 | [G08](Evidence/09-repos.md#g08) | [YanjieZe/GMR](https://github.com/YanjieZe/GMR/tree/25f56db79ac411258b377b6d4ccba0c8ff3372ac) | 若使用真人动作库，核查动作重定向过程。 | — |
| 10 配套资源 | [X08](Evidence/10-assets.md#x08) | [EmArm · 意图识别数据](https://doi.org/10.6084/m9.figshare.30360328) | 若转向意图识别，先核查实际公开的数据结构。 | — |
| 10 配套资源 | [X10](Evidence/10-assets.md#x10) | [GENEA 2022 · 评分、刺激与分析](https://doi.org/10.5281/zenodo.6940057) | 若做匹配盲评，查评分与平票处理。 | — |

[返回四部分目录](README.md) · [P0](#p0) · [P1](#p1) · [P2](#p2)
