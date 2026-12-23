# 研究文献索引

截至 2026-12-23 的首轮选读 · [返回入口](../README.md) · [BibTeX 题录](robot-skin-reflex.bib)

40 条记录包括 31 篇期刊、会议或书章文献，1 部专著，7 篇按 arXiv 版本登记的论文，以及 1 个作者项目页。29 条 DOI 通过 Crossref 批量核对，另 2 条来自中文期刊题录。已出版版本优先采用卷期年。按预印本登记只说明本轮核对的版本。索引依据摘要、论文片段、作者页与出版记录编写，未逐篇全文复核。每条末句中的实验建议属于本项目的推论。

**时间有限时**，先读 R13 理清系统，再读 R07、R01 确定如何比较动作，接着用 R02、R03、R05 检查创新边界，最后读 R18、R22 质疑是否需要更密的皮肤。R29 起为第二模块的储备。

## 最接近本项目的反应研究

### R01 · Babayeva, Rustler, Hoffmann（2026）

[Design and Human Evaluation of Tactile Withdrawal Reflexes for a Skin-Covered Robot Arm](https://arxiv.org/abs/2607.22249)
arXiv 预印本 · 2607.22249

最接近反应选择的对照。15 人比较统一回撤、部位相关关节回撤、局部法向回撤。统一动作在若干主观项更优，法向方案的恰当性更高。机械臂结论不能直接移植到双足机器人。

### R02 · Jeong, Ma, Kim 等（2026）

[Temporally Decoupled Touch-Responsive Humanoid Interaction with Interruptible Motion Execution](https://tmjeong1103.github.io/TRHI/)
作者项目页，标注 Humanoids 2026 接收

上半身平台把快速中断、较慢的类别和视觉更新分开，等合适的姿态节点再改向。约 14 ms 是命令级推算，不含等待节点和执行器。需跟进正式论文。

### R03 · Wang, Li, Chen 等（2026）

[ReflexArc: Bottom-Up Integration of Instantaneous Tactile Reflexes into Whole-Body Humanoid Control](https://arxiv.org/abs/2611.04424)
arXiv 预印本 · 2611.04424

G1 上把保护性回撤与全身策略配合，关注冲击与恢复。对照延迟比单报控制频率更有说服力。[项目页](https://minusmodulo.github.io/reflexarc-website/)查阅时标示代码待发布。

### R04 · Rozlivek, Roncone, Pattacini 等（2025）

[HARMONIOUS—Human-Like Reactive Motion Control and Multimodal Perception for Humanoid Robots](https://doi.org/10.1109/TRO.2024.3502216)
IEEE Transactions on Robotics 41，378–393 · DOI 10.1109/TRO.2024.3502216

iCub 将视觉、接近和触觉形成的约束加入双臂运动控制。可比较触前避让与触后反应，最小急动度并不能替代人对动作恰当性的判断。

### R05 · Tang, Yin, Zhang 等（2026）

[Embodied sensorimotor integration for whole-arm tactile sensing and adaptive robotic manipulation](https://doi.org/10.1038/s44460-026-00097-1)
Nature Sensors 1(8)，681–690 · DOI 10.1038/s44460-026-00097-1

香港科技大学 EmArm 将软光学皮肤、本体感知和动作闭环整合。抓取、避障和触碰区分提供整臂先例，仍需单独验证社交反应。[校方说明](https://seng.hkust.edu.hk/news/20261016/hkust-engineering-develops-embodied-robotic-arm-emarm-human-touch-sensing)

### R06 · Duong（2025）

[A tactile reflex arc for physical human–robot interaction](https://doi.org/10.1016/j.mechatronics.2025.103307)
Mechatronics 107，103307 · DOI 10.1016/j.mechatronics.2025.103307

三自由度机械臂以皮肤力分布估计外力，按动力学模型产生退让。可作解释性控制参照，要求相应的力信息。

### R07 · Lehmann, Rojik, Friebe 等（2022）

[Hey, Robot! An Investigation of Getting Robot’s Attention Through Touch](https://doi.org/10.1007/978-3-031-24667-8_35)
Social Robotics 13817，388–401 · DOI 10.1007/978-3-031-24667-8_35

让人触碰 NAO 或 Pepper 的手以引起注意。受触手向后更受偏好，另一侧动作选择因平台而异。给出了跨机体移植需实测的理由。

### R08 · Block, Seifi, Hilliges 等（2023）

[In the Arms of a Robot: Designing Autonomous Hugging Robots with Intra-Hug Gestures](https://doi.org/10.1145/3526110)
ACM Transactions on Human-Robot Interaction 12(2)，1–49 · DOI 10.1145/3526110

HuggieBot 研究拥抱内的保持、摩擦、轻拍与挤压。将手势识别、回应偏好和机器人行为验证拆开，适合借鉴研究设计。

## 电子皮肤、感知系统及替代路线

### R09 · Dahiya, Metta, Valle 等（2010）

[Tactile Sensing—From Humans to Humanoids](https://doi.org/10.1109/TRO.2009.2033627)
IEEE Transactions on Robotics 26(1)，1–20 · DOI 10.1109/TRO.2009.2033627

触觉机器人学基础综述。从触觉功能及任务反推传感指标，可用来界定触觉单元、分辨率和感知能力。

### R10 · Maiolino, Maggiali, Cannata 等（2013）

[A Flexible and Robust Large Scale Capacitive Tactile System for Robots](https://doi.org/10.1109/JSEN.2013.2258149)
IEEE Sensors Journal 13(10)，3910–3917 · DOI 10.1109/JSEN.2013.2258149

三角模块、电容测量与柔性介质，关注曲面贴合及迟滞。给前臂贴片的重新标定提供历史背景。

### R11 · Mittendorfer, Yoshida, Cheng（2015）

[Realizing whole-body tactile interactions with a self-organizing, multi-modal artificial skin on a humanoid robot](https://doi.org/10.1080/01691864.2014.952493)
Advanced Robotics 29(1)，51–67 · DOI 10.1080/01691864.2014.952493

HRP-2 通过探索学习传感与运动的关系，利用体表接触反馈处理物体。全身触觉动作闭环已有早期先例。

### R12 · Bergner, Dean-Leon, Guadarrama-Olvera 等（2019）

[Evaluation of a Large Scale Event Driven Robot Skin](https://doi.org/10.1109/LRA.2019.2930493)
IEEE Robotics and Automation Letters 4(4)，4247–4254 · DOI 10.1109/LRA.2019.2930493

以 H1（REEM-C 平台）评估事件式大面积皮肤，涉及 47 个贴片、1260 个单元。勿与宇树 H1 混同。可借鉴带宽和处理开销评价。

### R13 · Cheng, Dean-Leon, Bergner 等（2019）

[A Comprehensive Realization of Robot Skin: Sensors, Sensing, Control, and Applications](https://doi.org/10.1109/JPROC.2019.2933348)
Proceedings of the IEEE 107(10)，2034–2051 · DOI 10.1109/JPROC.2019.2933348

从单元、空间映射到控制与应用的系统性入口。建议最先阅读，用同一组问题整理不同硬件。

### R14 · Bao, Tao, Zhao 等（2023）

[Integrated intelligent tactile system for a humanoid robot](https://doi.org/10.1016/j.scib.2023.04.019)
Science Bulletin 68(10)，1027–1037 · DOI 10.1016/j.scib.2023.04.019

阈值调节支持抓取的感知反馈系统。抓持物体的控制目标与被人轻拍时的社交回应有别。

### R15 · 张聘、姜山、韩成 等（2026）

[面向智能机器人的大面积电子皮肤感知系统](https://doi.org/10.3901/JME.260162)
机械工程学报 62(11)，241–248 · DOI 10.3901/JME.260162

大面积压力分布读出，展示触摸模态识别与碰撞检测。适合引用到国内研究现状，勿外推为已解决多种拟人反应。

### R16 · Li, Da, Shi 等（2026）

[Large-scale iontronic skins with neural-hierarchical processing architecture](https://doi.org/10.1038/s42256-026-01325-6)
Nature Machine Intelligence 8(11)，1733–1744 · DOI 10.1038/s42256-026-01325-6

南方科技大学等提出分层读出与编码，应对高密度阵列的带宽与延迟。器件密度提升仍需任务层验证。[基金委介绍](https://www.nsfc.gov.cn/p1/3381/2825/144425.html)

### R17 · Xu, Zhong, Zhang 等（2024）

[CushSense: Soft, Stretchable, and Comfortable Tactile-Sensing Skin for Physical Human-Robot Interaction](https://doi.org/10.1109/ICRA57147.2024.10610014)
2024 IEEE International Conference on Robotics and Automation (ICRA)，5694–5701 · DOI 10.1109/ICRA57147.2024.10610014

CushSense 柔软织物式全臂皮肤面向物理交互。关联仓库有逐单元标定示例，可借鉴贴片间一致性检查。

### R18 · Iskandar, Albu-Schäffer, Dietrich（2024）

[Intrinsic sense of touch for intuitive physical human-robot interaction](https://doi.org/10.1126/scirobotics.adn4008)
Science Robotics 9(93)，eadn4008 · DOI 10.1126/scirobotics.adn4008

高分辨率关节力矩感知也能在特定平台定位触碰。用作挑战电子皮肤必要性的反例，和仅使用本体信息的方案比较。

## 社会触觉、数据、评价与运动执行

### R19 · Huisman（2017）

[Social Touch Technology: A Survey of Haptic Technology for Social Touch](https://doi.org/10.1109/TOH.2017.2650221)
IEEE Transactions on Haptics 10(3)，391–408 · DOI 10.1109/TOH.2017.2650221

社会触觉技术综述。先分清人触机器人、机器人触人和远程触觉所问的问题。

### R20 · Jung, Poel, Poppe 等（2017）

[Automatic recognition of touch gestures in the corpus of social touch](https://doi.org/10.1007/s12193-016-0232-9)
Journal on Multimodal User Interfaces 11(1)，81–96 · DOI 10.1007/s12193-016-0232-9

CoST 用假臂压力阵列研究 14 类手势、三档方式和跨人差异。适合输入侧任务，未记录受触人的全身动作。

### R21 · Ren, Eldardeer, Cocchella 等（2026）

[Mapping Embodied Affective Touch Strategies on a Humanoid Robot](https://arxiv.org/abs/2605.11825)
arXiv 预印本 · 2605.11825

iCub 上的情感触摸因身体区域而变化。动作和压力线索在不同部位的作用值得分开比较，不等于已知触摸者意图。

### R22 · Crowder, Zhang, Block 等（2026）

[Requirement-Driven Design of Whole-Body Social Tactile Sensing via Virtual Human-Robot Interaction](https://arxiv.org/abs/2607.11690)
arXiv 预印本 · 2607.11690

以虚拟交互反推传感器位置与密度。可借鉴空间降采样实验，虚拟几何接触不能替代实测压力。

### R23 · Bartneck, Kulić, Croft 等（2009）

[Measurement Instruments for the Anthropomorphism, Animacy, Likeability, Perceived Intelligence, and Perceived Safety of Robots](https://doi.org/10.1007/s12369-008-0001-3)
International Journal of Social Robotics 1(1)，71–81 · DOI 10.1007/s12369-008-0001-3

Godspeed 量表覆盖拟人性、生命感、喜爱度、感知智能和感知安全。任务恰当性和真实物理安全需另测。

### R24 · Xu, Lv, Yan 等（2024）

[Inter-X: Towards Versatile Human-Human Interaction Analysis](https://doi.org/10.1109/CVPR52733.2024.02101)
2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)，22260–22271 · DOI 10.1109/CVPR52733.2024.02101

Inter-X 提供双人交互运动与标注，可筛选受触方、动作先后和姿态。几何接近不能证明真实接触力或反应因果。

### R25 · Maluleke, Ni, Horiuchi 等（2026）

[Social Humanoid: Socially Responsive Human-Humanoid Interaction](https://arxiv.org/abs/2611.08407)
arXiv 预印本 · 2611.08407

双人动作重定向与高层响应生成、低层全身跟踪相结合。可借鉴搭档动作与反应的衔接，输入模态有别于皮肤实测。

### R26 · Luo, Yuan, Wang 等（2026）

[SONIC: Supersizing motion tracking for natural humanoid whole-body control](https://doi.org/10.1126/scirobotics.aed4592)
Science Robotics 11(117)，eaed4592 · DOI 10.1126/scirobotics.aed4592

SONIC 正式期刊版，适用于跟踪给定动作。参考序列的生成、触碰含义与触发时机由上游负责。引用时区分 2025 年预印本。

### R27 · Liao, Shao, Long 等（2026）

[SuperMimic: Scaling Humanoid Whole-Body Control with One Differentiable World Model](https://arxiv.org/abs/2610.28480)
arXiv 预印本 · 2610.28480

SuperMimic 研究可微世界模型与动作跟踪训练效率。只有现有跟踪器出现可复现瓶颈时再评估训练成本。

### R28 · Yu, Wang, Zhang 等（2026）

[ThorArena: Benchmarking Humanoid Physical Interaction with Human Motion-Force Demonstrations](https://arxiv.org/abs/2607.06052)
arXiv 预印本 · 2607.06052

ThorArena 将人体运动与双手施力同步记录并在仿真中回放。可借鉴外力与动作对齐，但手端主动施力有别于被触者的全身受力。

## 反射、运动控制与类脑计算

### R29 · Sherrington（1906）

[The Integrative Action of the Nervous System](https://wellcomecollection.org/works/vmnsghdf)
Charles Scribner’s Sons

历史起点。由孤立反射追问多个输入怎样协调为动作。用来梳理问题来源，不作机器人毫秒阈值依据。

### R30 · Brooks（1986）

[A robust layered control system for a mobile robot](https://doi.org/10.1109/JRA.1986.1087032)
IEEE Journal on Robotics and Automation 2(1)，14–23 · DOI 10.1109/JRA.1986.1087032

分层行为控制允许较简单行为先独立运作。工程启发在于先验证可用的快速反应，再加入复杂行为与仲裁。

### R31 · Todorov, Jordan（2002）

[Optimal feedback control as a theory of motor coordination](https://doi.org/10.1038/nn963)
Nature Neuroscience 5(11)，1226–1235 · DOI 10.1038/nn963

最优反馈控制把冗余自由度与任务代价联系起来。可以只约束触点离开和身体稳定，允许多种关节轨迹。

### R32 · Pruszynski, Scott（2012）

[Optimal feedback control and the long-latency stretch response](https://doi.org/10.1007/s00221-012-3041-8)
Experimental Brain Research 218(3)，341–359 · DOI 10.1007/s00221-012-3041-8

长潜伏期牵张反应与任务相关反馈的综述。机械扰动后的牵张反应不能直接等同于皮肤轻拍后的注意转向。

### R33 · Peterson, Riley, Krepkovich 等（2014）

[Withdrawal reflexes in the upper limb adapt to arm posture and stimulus location](https://doi.org/10.1002/mus.23987)
Muscle & Nerve 49(5)，716–723 · DOI 10.1002/mus.23987

上肢防御反应的姿态和刺激位置实验。等长条件下的末端力和肌电证据可启发交叉设计，不能直接作为社交触觉轨迹真值。

### R34 · Hassabis, Kumaran, Summerfield 等（2017）

[Neuroscience-Inspired Artificial Intelligence](https://doi.org/10.1016/j.neuron.2017.06.011)
Neuron 95(2)，245–258 · DOI 10.1016/j.neuron.2017.06.011

神经科学与人工智能之间如何迁移计算原理的综述。可以从状态依赖这一可测试的假设入手。

### R35 · Kim, Chortos, Xu 等（2018）

[A bioinspired flexible organic artificial afferent nerve](https://doi.org/10.1126/science.aao0098)
Science 360(6392)，998–1003 · DOI 10.1126/science.aao0098

人工传入神经展示压力输入、脉冲编码与整合。把输入编码和动作策略分别评估。

### R36 · Lee, Tan, Yao 等（2019）

[A neuro-inspired artificial peripheral nervous system for scalable electronic skins](https://doi.org/10.1126/scirobotics.aax2198)
Science Robotics 4(32)，eaax2198 · DOI 10.1126/scirobotics.aax2198

异步编码电子皮肤关注规模扩展和时序，提供研究事件率与延迟的思路。传感时间分辨率不能当作整机响应时间。

### R37 · Wang, Jiang, Zhong 等（2023）

[Neuromorphic sensorimotor loop embodied by monolithically integrated, low-voltage, soft e-skin](https://doi.org/10.1126/science.ade0086)
Science 380(6646)，735–742 · DOI 10.1126/science.ade0086

软电子皮肤集成多模态输入、脉冲生成和闭环驱动。展示器件层的感觉运动回路，与全身反应策略处于不同层级。

### R38 · Zador, Escola, Richards 等（2023）

[Catalyzing next-generation Artificial Intelligence through NeuroAI](https://doi.org/10.1038/s41467-023-37180-x)
Nature Communications 14(1)，1597 · DOI 10.1038/s41467-023-37180-x

NeuroAI 观点文章，强调具身任务中的适应与评价。适合支撑跨姿态测试的研究动机，不提供性能基准。

### R39 · 王瑞东、王睿、张天栋 等（2024）

[机器人类脑智能研究综述](https://doi.org/10.16383/j.aas.c230705)
自动化学报 50(8)，1485–1501 · DOI 10.16383/j.aas.c230705

中文综述按感知、决策和控制梳理机器人类脑智能。作为第二模块的术语和引文入口。

### R40 · Gao, Zhang, Zhang 等（2025）

[A neuromorphic robotic electronic skin with active pain and injury perception](https://doi.org/10.1073/pnas.2520922122)
Proceedings of the National Academy of Sciences 122(52)，e2520922122 · DOI 10.1073/pnas.2520922122

香港城市大学等提出带保护性触发和受损定位的神经形态皮肤。工程上的伤害信号检测不等于主观痛觉，也未直接解释人体施力规律。
