# 四　长期研究与类脑反射

[四部分目录](README.md) · [一　领域题录](reading-list.md) · [二　信息提取](Evidence/README.md) · [三　大创](undergraduate.md) · [四　长期](long-term.md)

长期以类脑反射和施力调节为核心。优先找能约束反馈通路、能区分不同解释的实证及模型，尤其保留被动力学和传统控制对照。相似的轨迹可能由不同机制产生。

**选入 50 条学术记录、9 项资源。** 先按当前用途分档，再按第一、二部分的模块与条目顺序排列。编号打开提取卡，题名打开来源。末列对应另一份清单中的优先级，空缺表示未选入。资源单列，不增加论文数。

**[P0 · 核心精读](#p0)**　10 条学术记录、0 项资源。直接关系到神经机制的假设、可观察预测和反例。

**[P1 · 方法与证据](#p1)**　17 条学术记录、4 项资源。建立候选通路、选择观测量、复查实现或准备复现时使用。

**[P2 · 按需查阅](#p2)**　23 条学术记录、5 项资源。延伸到多模态、全身、社交或不同应用平台时查阅。

## P0

**核心精读**　直接关系到神经机制的假设、可观察预测和反例。

| 模块 | 编号 | 题名与出处 | 本档阅读重点 | 大创 |
|---|---|---|---|---|
| 01 受触与控制 | [R03](Evidence/01-response.md#r03) | [ReflexArc: Bottom-Up Integration of Instantaneous Tactile Reflexes into Whole-Body Humanoid Control](https://arxiv.org/abs/2611.04424) | 以全身工程控制作参照，检验神经模型能否增加可测的解释力。 | P0 |
| 01 受触与控制 | [R71](Evidence/01-response.md#r71) | [A Bio-Plausible Approach to Realizing Heat-Evoked Nociceptive Withdrawal Reflex on the Upper Limb of a Humanoid Robot](https://doi.org/10.1109/LRA.2023.3268624) | 拆解感觉编码、突触学习与运动输出，检查时间和空间总和效应。 | P0 |
| 04 反射理论 | [R31](Evidence/04-principles.md#r31) | [Optimal feedback control as a theory of motor coordination](https://doi.org/10.1038/nn963) | 对照任务代价驱动的控制与神经通路解释。 | P1 |
| 04 反射理论 | [R32](Evidence/04-principles.md#r32) | [Optimal feedback control and the long-latency stretch response](https://doi.org/10.1007/s00221-012-3041-8) | 区分牵张反应时窗与任务相关修正的证据。 | P1 |
| 06 神经与肌骨 | [R58](Evidence/06-feedback.md#r58) | [Long-Latency Feedback Coordinates Upper-Limb and Hand Muscles during Object Manipulation Tasks](https://doi.org/10.1523/ENEURO.0129-15.2016) | 为跨关节反馈提出肩手调节的相对时序预测。 | P0 |
| 06 神经与肌骨 | [R60](Evidence/06-feedback.md#r60) | [Predicting Perturbed Human Arm Movements in a Neuro-Musculoskeletal Model to Investigate the Muscular Force Response](https://doi.org/10.3389/fbioe.2020.00308) | 分离肌肉骨骼的被动响应与延迟神经反馈。 | P2 |
| 06 神经与肌骨 | [R61](Evidence/06-feedback.md#r61) | [Role and modulation of various spinal pathways for human upper limb control in different gravity conditions](https://doi.org/10.1371/journal.pcbi.1012069) | 同一轨迹可能来自不同通路调节，寻找能区分机制的额外观测。 | — |
| 06 神经与肌骨 | [R62](Evidence/06-feedback.md#r62) | [Closed-loop coupling of both physiological spindle model and spinal pathways for sensorimotor control of human center-out reaching](https://doi.org/10.3389/fncom.2025.1575630) | 拆解肌梭、脊髓反馈与上肢动力学怎样闭环。 | — |
| 06 神经与肌骨 | [R72](Evidence/06-feedback.md#r72) | [Location-specific and task-dependent modulation of cutaneous reflexes in intrinsic human hand muscles](https://doi.org/10.1016/j.clinph.2005.09.017) | 用肌肉、手指与任务的交互约束模型，避免仅拟合末端运动。 | P0 |
| 07 规律迁移 | [R68](Evidence/07-transfer.md#r68) | [Neuromorphic Model of Reflex for Realtime Human-Like Compliant Control of Prosthetic Hand](https://doi.org/10.1007/s10439-020-02596-9) | 对照神经形态假手如何把反馈映射为接触顺应性。 | P1 |

[返回四部分目录](README.md) · [P0](#p0) · [P1](#p1) · [P2](#p2)

## P1

**方法与证据**　建立候选通路、选择观测量、复查实现或准备复现时使用。

| 模块 | 编号 | 题名与出处 | 本档阅读重点 | 大创 |
|---|---|---|---|---|
| 01 受触与控制 | [R06](Evidence/01-response.md#r06) | [A tactile reflex arc for physical human–robot interaction](https://doi.org/10.1016/j.mechatronics.2025.103307) | 用传统力学控制检验是否必须引入神经层。 | P1 |
| 04 反射理论 | [R29](Evidence/04-principles.md#r29) | [The Integrative Action of the Nervous System](https://wellcomecollection.org/works/vmnsghdf) | 回溯反射整合与协同概念的来源。 | — |
| 04 反射理论 | [R33](Evidence/04-principles.md#r33) | [Withdrawal reflexes in the upper limb adapt to arm posture and stimulus location](https://doi.org/10.1002/mus.23987) | 检查空间回撤方向能否跨姿态预测。 | P0 |
| 04 反射理论 | [R35](Evidence/04-principles.md#r35) | [A bioinspired flexible organic artificial afferent nerve](https://doi.org/10.1126/science.aao0098) | 研究压力信号如何转成传入脉冲。 | — |
| 04 反射理论 | [R36](Evidence/04-principles.md#r36) | [A neuro-inspired artificial peripheral nervous system for scalable electronic skins](https://doi.org/10.1126/scirobotics.aax2198) | 检查异步事件编码在多通道下的延迟。 | — |
| 04 反射理论 | [R37](Evidence/04-principles.md#r37) | [Neuromorphic sensorimotor loop embodied by monolithically integrated, low-voltage, soft e-skin](https://doi.org/10.1126/science.ade0086) | 对照传感、脉冲与执行反馈的器件级实现。 | — |
| 04 反射理论 | [R40](Evidence/04-principles.md#r40) | [A neuromorphic robotic electronic skin with active pain and injury perception](https://doi.org/10.1073/pnas.2520922122) | 比较伤害检测和传感器自身受损的编码。 | — |
| 06 神经与肌骨 | [R53](Evidence/06-feedback.md#r53) | [Signals in tactile afferents from the fingers eliciting adaptive motor responses during precision grip](https://doi.org/10.1007/BF00236210) | 约束滑移、握力与负载的反馈关系。 | P1 |
| 06 神经与肌骨 | [R54](Evidence/06-feedback.md#r54) | [A Rapid Tactile-Motor Reflex Automatically Guides Reaching toward Handheld Objects](https://doi.org/10.1016/j.cub.2016.01.027) | 研究单侧触觉怎样影响另一侧的运动。 | — |
| 06 神经与肌骨 | [R55](Evidence/06-feedback.md#r55) | [Voluntary modification of rapid tactile-motor responses during reaching differs from its visuomotor counterpart](https://doi.org/10.1152/jn.00232.2020) | 区分指令可改变与难以改变的快速反应成分。 | — |
| 06 神经与肌骨 | [R56](Evidence/06-feedback.md#r56) | [The Temporal Evolution of Feedback Gains Rapidly Update to Task Demands](https://doi.org/10.1523/JNEUROSCI.5669-12.2013) | 检查任务进程能否作为调节反馈增益的变量。 | P1 |
| 06 神经与肌骨 | [R57](Evidence/06-feedback.md#r57) | [Goal-Dependent Modulation of Fast Feedback Responses in Primary Motor Cortex](https://doi.org/10.1523/JNEUROSCI.4520-13.2014) | 核对皮层活动和目标变化之间的时间关系。 | — |
| 06 神经与肌骨 | [R59](Evidence/06-feedback.md#r59) | [Understanding upper-limb movements via neurocomputational models of the sensorimotor system and neurorobotics: where we stand](https://doi.org/10.1007/s10462-023-10694-y) | 选择神经模型层级与可解释的观测量。 | — |
| 06 神经与肌骨 | [R63](Evidence/06-feedback.md#r63) | [The roles of internal dynamics and proprioceptive feedback in motor cortex during movement execution](https://doi.org/10.1016/j.neucom.2025.129551) | 分离网络内部动力学和本体反馈的贡献。 | — |
| 06 神经与肌骨 | [R64](Evidence/06-feedback.md#r64) | [Purely Mechanical Muscle Length Feedback Enables Embodied Reflexive Control in Musculoskeletal Robots](https://doi.org/10.1002/aisy.70590) | 建立纯机械反馈对照，检验反射样运动是否有更简单的解释。 | — |
| 06 神经与肌骨 | [R73](Evidence/06-feedback.md#r73) | [Integration of proprioceptive and visual feedback during online control of reaching](https://doi.org/10.1152/jn.00639.2020) | 对照动态感觉整合模型，比较冲突条件下的反应幅度和方差。 | P0 |
| 07 规律迁移 | [R67](Evidence/07-transfer.md#r67) | [Grip-force modulation in human-to-human object handovers: effects of sensory and kinematic manipulations](https://doi.org/10.1038/s41598-020-79129-w) | 对照抓握与负载转移中的感觉调节。 | P2 |
| 09 代码 | [G11](Evidence/09-repos.md#g11) | [MyoHub/myosuite](https://github.com/MyoHub/myosuite/tree/16bee1a93a33f373337ac42a144f9ec944d9c4cc) | 先在肌骨仿真中测试姿态和负载的混杂效应。 | — |
| 10 配套资源 | [X03](Evidence/10-assets.md#x03) | [sc_modulation · 上位与脊髓调节](https://github.com/AliceBrue/sc_modulation/tree/213709bfe8677b3d2eea4bfa1d1306baabd009fc) | 查 R61 的参数定义，评估可复用的仿真条件。 | — |
| 10 配套资源 | [X11](Evidence/10-assets.md#x11) | [DaRUS · arm26 肌梭闭环模型](https://doi.org/10.18419/DARUS-4765) | 核查 R62 专用模型、基础模拟器和条款。 | — |
| 10 配套资源 | [X13](Evidence/10-assets.md#x13) | [Dryad · Kasuga 在线伸手运动学与肌电](https://doi.org/10.5061/dryad.b2rbnzsdf) | 核对触发时刻与肌电处理，选择区分模型预测的扰动条件。 | P0 |

[返回四部分目录](README.md) · [P0](#p0) · [P1](#p1) · [P2](#p2)

## P2

**按需查阅**　延伸到多模态、全身、社交或不同应用平台时查阅。

| 模块 | 编号 | 题名与出处 | 本档阅读重点 | 大创 |
|---|---|---|---|---|
| 01 受触与控制 | [R01](Evidence/01-response.md#r01) | [Design and Human Evaluation of Tactile Withdrawal Reflexes for a Skin-Covered Robot Arm](https://arxiv.org/abs/2607.22249) | 对比不同内部控制产生的动作能否被观察者区分。 | P0 |
| 01 受触与控制 | [R02](Evidence/01-response.md#r02) | [Temporally Decoupled Touch-Responsive Humanoid Interaction with Interruptible Motion Execution](https://tmjeong1103.github.io/TRHI/) | 将慢速动作切换作为上位调节的工程对照。 | P0 |
| 01 受触与控制 | [R04](Evidence/01-response.md#r04) | [HARMONIOUS—Human-Like Reactive Motion Control and Multimodal Perception for Humanoid Robots](https://doi.org/10.1109/TRO.2024.3502216) | 扩展到多感官约束下的双臂协调。 | P2 |
| 01 受触与控制 | [A07](Evidence/01-response.md#a07) | [Uni-VLaT: Whole-Body Tactile Adaptation of VLA Policies for Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.35450) | 比较预测表征和显式反馈状态的输入需求。 | P1 |
| 01 受触与控制 | [A08](Evidence/01-response.md#a08) | [Creating an Affective Robot That Feels Both Touch and Emotion](https://doi.org/10.1109/TAFFC.2025.3647658) | 研究历史依赖时区分情绪状态与生理反馈变量。 | P2 |
| 02 感知输入 | [R09](Evidence/02-sensing.md#r09) | [Tactile Sensing—From Humans to Humanoids](https://doi.org/10.1109/TRO.2009.2033627) | 对照人体感受器功能与硬件能提供的观测。 | — |
| 02 感知输入 | [R11](Evidence/02-sensing.md#r11) | [Realizing whole-body tactile interactions with a self-organizing, multi-modal artificial skin on a humanoid robot](https://doi.org/10.1080/01691864.2014.952493) | 需要身体图式时研究感觉运动映射。 | — |
| 02 感知输入 | [R12](Evidence/02-sensing.md#r12) | [Evaluation of a Large Scale Event Driven Robot Skin](https://doi.org/10.1109/LRA.2019.2930493) | 检查事件读出速率对闭环延迟的影响。 | — |
| 02 感知输入 | [R16](Evidence/02-sensing.md#r16) | [Large-scale iontronic skins with neural-hierarchical processing architecture](https://doi.org/10.1038/s42256-026-01325-6) | 高通道输入时考察分层压缩。 | — |
| 02 感知输入 | [R18](Evidence/02-sensing.md#r18) | [Intrinsic sense of touch for intuitive physical human-robot interaction](https://doi.org/10.1126/scirobotics.adn4008) | 探索关节力矩与皮肤输入的互补关系。 | P2 |
| 03 动作与执行 | [R28](Evidence/03-motion.md#r28) | [ThorArena: Benchmarking Humanoid Physical Interaction with Human Motion-Force Demonstrations](https://arxiv.org/abs/2607.06052) | 对照外部负载下的全身控制表现。 | P2 |
| 04 反射理论 | [R30](Evidence/04-principles.md#r30) | [A robust layered control system for a mobile robot](https://doi.org/10.1109/JRA.1986.1087032) | 比较低层模块和上位控制的组织关系。 | — |
| 04 反射理论 | [R34](Evidence/04-principles.md#r34) | [Neuroscience-Inspired Artificial Intelligence](https://doi.org/10.1016/j.neuron.2017.06.011) | 借神经启发 AI 综述区分计算原则与生物类比。 | — |
| 04 反射理论 | [R38](Evidence/04-principles.md#r38) | [Catalyzing next-generation Artificial Intelligence through NeuroAI](https://doi.org/10.1038/s41467-023-37180-x) | 对照具身任务中如何验证神经启发模型。 | — |
| 04 反射理论 | [R39](Evidence/04-principles.md#r39) | [机器人类脑智能研究综述](https://doi.org/10.16383/j.aas.c230705) | 补充国内类脑机器人技术脉络。 | — |
| 05 行为与评价 | [R42](Evidence/05-human.md#r42) | [Effects of Robot’s Awareness and its Subtle Reactions Toward People’s Perceived Feelings in Touch Interaction](https://doi.org/10.20965/jrm.2020.p0043) | 区分机制变化与观察者对觉察状态的解释。 | P0 |
| 05 行为与评价 | [R46](Evidence/05-human.md#r46) | [Electrophysiological activity underlying motor inhibition facilitated by touch](https://doi.org/10.1093/cercor/bhaf009) | 扩展到抑制控制时查脑电与停止任务。 | P2 |
| 05 行为与评价 | [R47](Evidence/05-human.md#r47) | [Touch-Related Electrophysiology Activity Promotes Human Movements Initiation](https://doi.org/10.1109/TNSRE.2026.3710353) | 扩展到动作启动时查多模态观测。 | P2 |
| 05 行为与评价 | [R51](Evidence/05-human.md#r51) | [The GENEA Challenge 2022: A large evaluation of data-driven co-speech gesture generation](https://doi.org/10.1145/3536221.3558058) | 将主观感受作为机制模型的外部评价。 | P1 |
| 06 神经与肌骨 | [A06](Evidence/06-feedback.md#a06) | [Effects of passive interpersonal light touch during walking on postural control responses: An exploratory study](https://doi.org/10.1016/j.humov.2022.103051) | 若研究行走中受触，核对持续轻触对姿势的影响。 | — |
| 07 规律迁移 | [R65](Evidence/07-transfer.md#r65) | [Guidelines for Robot-to-Human Handshake From the Movement Nuances in Human-to-Human Handshake](https://doi.org/10.3389/frobt.2022.758519) | 考察手臂与手部动作分段能否迁移到握手。 | P2 |
| 07 规律迁移 | [R66](Evidence/07-transfer.md#r66) | [Implementation and Evaluation of a Grip Behavior Model to Express Emotions for an Android Robot](https://doi.org/10.3389/frobt.2021.755150) | 比较情绪表达中的时序采样策略。 | — |
| 07 规律迁移 | [R69](Evidence/07-transfer.md#r69) | [A human-inspired object handover controller](https://doi.org/10.1177/0278364913488806) | 检验力控制策略变化与人类偏好之间的关系。 | P1 |
| 09 代码 | [G01](Evidence/09-repos.md#g01) | [robotology/react-control](https://github.com/robotology/react-control/tree/45dc7b9c180a372c4fecf9df4b969b4142cd16f0) | 需要接近与触觉反馈的传统实现时参考。 | — |
| 09 代码 | [G12](Evidence/09-repos.md#g12) | [clear-nus/TactileSGNet](https://github.com/clear-nus/TactileSGNet/tree/f224d3878d165dd2525c7664582ef7449bf0c689) | 开展脉冲编码前检查邻接结构和事件格式。 | — |
| 09 代码 | [G13](Evidence/09-repos.md#g13) | [robotology/peripersonal-space](https://github.com/robotology/peripersonal-space/tree/d3cf9768d29293c271441ba6e9a80e821f733bdc) | 将触前预测作为反馈的独立对照。 | — |
| 10 配套资源 | [X06](Evidence/10-assets.md#x06) | [NI-skins · 分层触觉阵列](https://github.com/jioy/NI-skins/tree/351ee0bddfb89338a02f9348e21afcdb250b5aee) | 需要高密度触觉的层级表示时查训练材料。 | — |
| 10 配套资源 | [X14](Evidence/10-assets.md#x14) | [Hugging Face · Uni-VLaT 机器人示范](https://huggingface.co/datasets/landauros/Uni-VLaT) | 比较机器人的预测式策略与神经反馈时查真实示范输入。 | P1 |

[返回四部分目录](README.md) · [P0](#p0) · [P1](#p1) · [P2](#p2)
