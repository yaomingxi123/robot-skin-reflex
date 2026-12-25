# 一　按领域查文献与资源

[四部分目录](README.md) · [一　领域题录](reading-list.md) · [二　信息提取](Evidence/README.md) · [三　大创](undergraduate.md) · [四　长期](long-term.md)

[下载 BibTeX 题录](robot-skin-reflex.bib) · [企业及代码详表](resources.md) · [复算记录](Evidence/checks.md)

共 81 条学术记录与 33 项配套资源。R01–R70 沿用首轮编号，R71–R73 补入类脑回撤和人体反馈研究。A01–A08 对应图书馆情境汇报第 22 页，保持原号并按领域归入各组。学术条目收录在 BibTeX 中，企业、仓库与数据入口另列。新增条目核到的材料层次见第二部分。

<a id="modules"></a>

| 模块 | 范围 | 查方法与结果 |
|---|---|---|
| [01　机器人怎样响应触碰（机器人学、控制理论、人机交互）](#m01) | R01–R08、R71、A07–A08 | [提取 11 条](Evidence/01-response.md) |
| [02　电子皮肤与可替代输入（传感器技术、材料科学、信号处理）](#m02) | R09–R18 | [提取 10 条](Evidence/02-sensing.md) |
| [03　社会触觉、双人动作与全身执行（人机交互、计算机视觉、机器人运动控制）](#m03) | R19–R28、A01–A02、A04–A05 | [提取 14 条](Evidence/03-motion.md) |
| [04　反射理论、控制与神经形态感知（神经生理学、控制理论、神经形态工程）](#m04) | R29–R40 | [提取 12 条](Evidence/04-principles.md) |
| [05　真人受触、条件生成与拟人性评价（行为科学、机器学习、实验心理学）](#m05) | R41–R52、A03 | [提取 13 条](Evidence/05-human.md) |
| [06　从触觉反馈到神经肌骨模型（运动神经科学、生物力学、计算神经科学）](#m06) | R53–R64、R72–R73、A06 | [提取 15 条](Evidence/06-feedback.md) |
| [07　从人的规律迁移到机器人（运动控制、生物力学、仿生机器人学）](#m07) | R65–R70 | [提取 6 条](Evidence/07-transfer.md) |
| [08　六家企业的能力边界（机器人系统工程、触觉感知、人机交互）](#m08) | E01–E06 | [提取 6 条](Evidence/08-industry.md) |
| [09　十三个仓库的可复用部分（机器人软件工程、机器学习、计算机仿真）](#m09) | G01–G13 | [提取 13 条](Evidence/09-repos.md) |
| [10　配套数据、模型与补充实现（数据科学、计算神经科学、机器人学）](#m10) | X01–X14 | [提取 14 条](Evidence/10-assets.md) |

<a id="m01"></a>

## 01　机器人怎样响应触碰（机器人学、控制理论、人机交互）

### R01 · Babayeva, Rustler, Hoffmann（2026）

[Design and Human Evaluation of Tactile Withdrawal Reflexes for a Skin-Covered Robot Arm](https://arxiv.org/abs/2607.22249)
arXiv 预印本 · 2607.22249

15 人比较统一回撤、部位相关关节回撤、局部法向回撤。统一动作在若干主观项得票更多，法向方案在恰当性投票中仅领先一票。该排序不足以说明普遍优势。机械臂结论不能直接移植到双足机器人。

### R02 · Jeong, Ma, Kim 等（2026）

[Temporally Decoupled Touch-Responsive Humanoid Interaction with Interruptible Motion Execution](https://tmjeong1103.github.io/TRHI/)
作者项目页，标注 Humanoids 2026 接收

上半身平台把快速中断、较慢的类别和视觉更新分开，等合适的姿态节点再改向。约 14 ms 是命令级推算，不含等待节点和执行器。60 次交互中 55 次选到预设转移，此指标评价预设行为执行，不能当作与真人选择的一致率。

### R03 · Wang, Li, Chen 等（2026）

[ReflexArc: Bottom-Up Integration of Instantaneous Tactile Reflexes into Whole-Body Humanoid Control](https://arxiv.org/abs/2611.04424)
arXiv 预印本 · 2611.04424

G1 上把保护性回撤与全身策略配合，利用人类换位动作先验塑造持续退让，关注冲击与恢复。要与“在相同条件下人是否选择退让”区分。[项目页](https://minusmodulo.github.io/reflexarc-website/)查阅时标示代码待发布。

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
Social Robotics 13817，388–401 · [作者稿 §4.1](https://arxiv.org/pdf/2209.00414)

让人触碰 NAO 或 Pepper 的手以引起注意。分平台看，最高票的动作都包含受触手后撤，但作者合并检验 p=0.13。作者稿表 1 的合计行与分组数相差一票，不能把方向趋势写作普遍偏好。

### R08 · Block, Seifi, Hilliges 等（2023）

[In the Arms of a Robot: Designing Autonomous Hugging Robots with Intra-Hug Gestures](https://doi.org/10.1145/3526110)
ACM Transactions on Human-Robot Interaction 12(2)，1–49 · DOI 10.1145/3526110

HuggieBot 研究拥抱内的保持、摩擦、轻拍与挤压。将手势识别、回应偏好和机器人行为验证拆开，适合借鉴研究设计。

### R71 · Wang 等（2023） · IEEE Robotics and Automation Letters

[A Bio-Plausible Approach to Realizing Heat-Evoked Nociceptive Withdrawal Reflex on the Upper Limb of a Humanoid Robot](https://doi.org/10.1109/LRA.2023.3268624) · [机构摘要](https://pure.johnshopkins.edu/en/publications/a-bio-plausible-approach-to-realizing-heat-evoked-nociceptive-wit/) · [信息提取](Evidence/01-response.md#r71)

人形机器人上验证部位和强度相关的回撤，并展示时间与空间总和效应。热伤害输入与轻拍的感受通路不同。

### A07 · Wang 等（2026） · arXiv 预印本

[Uni-VLaT: Whole-Body Tactile Adaptation of VLA Policies for Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.35450) · [项目与结果](https://ggkiller-air.github.io/Uni-VLaT/) · [数据](https://huggingface.co/datasets/landauros/Uni-VLaT) · [信息提取](Evidence/01-response.md#a07)

五项实机任务的平均成功率由无触觉时的 32% 升到 75%。该指标衡量任务达成，不能推断人体行为相似度。

### A08 · Burns 等（2025） · IEEE Transactions on Affective Computing

[Creating an Affective Robot That Feels Both Touch and Emotion](https://doi.org/10.1109/TAFFC.2025.3647658) · [机构题录](https://ellis-stuttgart.eu/publications/Burns25-TAC-Emotion/) · [信息提取](Evidence/01-response.md#a08)

实现随触碰变化的情感回应。人工情绪状态无法直接作为神经通路的生理证据。


[回到目录](#modules)

<a id="m02"></a>

## 02　电子皮肤与可替代输入（传感器技术、材料科学、信号处理）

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

从单元、空间映射到控制与应用的系统性入口。需要核实硬件与输入约束时查阅。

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


[回到目录](#modules)

<a id="m03"></a>

## 03　社会触觉、双人动作与全身执行（人机交互、计算机视觉、机器人运动控制）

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

### A01 · Schmuck 等（2025） · International Journal of Social Robotics

[SANG: Socially Aware Navigation Between Groups](https://doi.org/10.1007/s12369-025-01250-5) · [信息提取](Evidence/03-motion.md#a01)

研究报告较好的平滑性和群体交互指标。导航中的人类判断不能外推到受触后的拟人感。

### A02 · Arlt 等（2025） · 2025 IEEE-RAS 24th International Conference on Humanoid Robots (Humanoids)

[A Humanoid Robot Asks Humans for Help to Navigate Elevators](https://doi.org/10.1109/Humanoids65713.2025.11203138) · [作者稿](https://h2t.iar.kit.edu/pdf/Arlt2025.pdf) · [信息提取](Evidence/03-motion.md#a02)

在仿真与 ARMAR-7 实机中验证协作乘梯。人协助产生的成功不能归入完全自主执行。

### A04 · Allshire 等（2025） · Proceedings of The 9th Conference on Robot Learning

[Visual Imitation Enables Contextual Humanoid Control](https://proceedings.mlr.press/v305/allshire25a.html) · [项目](https://www.videomimic.net/) · [实现](https://github.com/hongsukchoi/VideoMimic) · [信息提取](Evidence/03-motion.md#a04)

实机演示坐立和上下楼梯。实验没有直接检验被触碰时能否打断坐姿动作。

### A05 · Zheng 等（2022） · IEEE Transactions on Robotics

[Autonomous Learning of Page Flipping Movements via Tactile Feedback](https://doi.org/10.1109/TRO.2022.3168731) · [DFKI](https://www.dfki.de/en/web/research/projects-and-publications/publication/13545) · [信息提取](Evidence/03-motion.md#a05)

七自由度机械臂和触觉夹爪完成实机验证。研究对象是纸张接触，未同时测人拍肩。


[回到目录](#modules)

<a id="m04"></a>

## 04　反射理论、控制与神经形态感知（神经生理学、控制理论、神经形态工程）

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


[回到目录](#modules)

<a id="m05"></a>

## 05　真人受触、条件生成与拟人性评价（行为科学、机器学习、实验心理学）

### R41 · Shiomi、Minato、Ishiguro（2017） · 机器人受触

[Subtle Reaction and Response Time Effects in Human-Robot Touch Interaction](https://doi.org/10.1007/978-3-319-70022-9_24)

Social Robotics 10652，242–251 · 作者稿 · [ERICA 实验](https://masahiroshiomi.jp/page/PDF/2017_ICSR_ERICA_Submit.pdf)

12 人体验拍肩后的微动作与不同等待时间。微动作影响被感知的拟人性。可复用作有无微动作的对照，不能由参与者偏好倒推出真人的启动时延。

### R42 · Shiomi、Minato、Ishiguro（2020） · 机器人受触

[Effects of Robot’s Awareness and its Subtle Reactions Toward People’s Perceived Feelings in Touch Interaction](https://doi.org/10.20965/jrm.2020.p0043)

Journal of Robotics and Mechatronics 32(1)，43–50 · [期刊摘要](https://www.fujipress.jp/jrm/rb/robot003200010043/) · [期刊全文 §4–5](https://www.jstage.jst.go.jp/article/jrobomech/32/1/32_43/_pdf)

20 人实验发现，机器人没有事先表现出觉察时，细微反应能提高拟人性评分。拟人评分的交互项 p=0.006，偏好评分的交互项 p=0.059。比较策略时需控制触前朝向与可见性，不能把“被观察者看出它已注意”当作内部注意状态。

### R43 · Kubota、Kimoto、Iio 等（2021） · 视频评价

[From When to When: Evaluating Naturalness of Reaction Time via Viewing Turn around Behaviors](https://doi.org/10.3390/app112311424)

Applied Sciences 11(23)，11424 · 期刊正文，实验 I、II

分开操纵触碰至起动的等待和转身持续时间。不同人像、机器人对应的自然度偏好组合有差异。两个时长单独记，不能把某一形态上最受欢迎的组合当成人体常数。

### R44 · Blythe、Hamdani、Barnes（2024） · 真人受触

[Tactile engagement of prospective next speakers in Indonesian multiparty conversations](https://doi.org/10.1017/S0047404523000441)

Language in Society 53(4)，671–705 · [会话语料分析](https://www.cambridge.org/core/journals/language-in-society/article/tactile-engagement-of-prospective-next-speakers-in-indonesian-multiparty-conversations/E77E1EF41A3F1E2CEE45A1FD02FAA3DD)

多人谈话中，触碰和提问可以共同引导受触者把目光转向对方。借鉴逐事件记录目光、发声和应答顺序。自然会话同时包含多种线索，无法单独估计轻拍的因果效应。

### R45 · Hitzmann、Sumioka、Shiomi（2023） · 机器人拍人

[Touch Me Right: Lateral Preferences During Touch in Human-Robot-Interactions](https://doi.org/10.1109/RO-MAN57019.2023.10309439)

2023 32nd IEEE International Conference on Robot and Human Interactive Communication (RO-MAN)，323–330 · [作者稿](https://masahiroshiomi.jp/page/PDF/ROMAN2023_Arne_AcceptedVersion.pdf)

机器人拍肩发起问候，比较语音时机和挥手提示，左右肩差异值得控制。记录拍肩侧和提示时间。交互方向与人拍机器人相反，主观印象不能替代受触者的动作测量。

### R46 · Tang、Zhang、Wang 等（2025） · 人体抑制

[Electrophysiological activity underlying motor inhibition facilitated by touch](https://doi.org/10.1093/cercor/bhaf009)

Cerebral Cortex 35(2)，bhaf009 · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/39895056/)

20 人停止信号任务比较自我触碰、他人触碰和无触碰，测停止表现与脑电。用于设计“是否成功停下”和时序指标。按信号停止手指动作与自发中断拿取是两种任务。

### R47 · Tang、Wang、Zhang 等（2026） · 人体启动

[Touch-Related Electrophysiology Activity Promotes Human Movements Initiation](https://doi.org/10.1109/TNSRE.2026.3710353)

IEEE Transactions on Neural Systems and Rehabilitation Engineering 34，3199–3211 · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/42406664/)

触觉 Go/No-Go 任务中，触碰条件影响运动启动反应时。与 R46 配读，区分启动和抑制的测量。两项研究没有在同一次自然拍肩中测量二者的竞争。

### R48 · Monk、Boehm-Davis、Trafton（2004） · 任务恢复

[Recovering From Interruptions: Implications for Driver Distraction Research](https://doi.org/10.1518/hfes.46.4.650.56816)

Human Factors 46(4)，650–663 · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/15709327/)

任务切换实验比较打断时机、类型及年龄对恢复耗时的影响。可将恢复与首次回应分别计时。原任务涉及注意切换，不能直接预言伸手拿取哪个阶段最容易中断。

### R49 · Xu、Zhou、Yan 等（2024） · 在线反应生成

[ReGenNet: Towards Human Action-Reaction Synthesis](https://doi.org/10.1109/CVPR52733.2024.00173)

2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)，1759–1769 · [CVPR 正文](https://openaccess.thecvf.com/content/CVPR2024/papers/Xu_ReGenNet_Towards_Human_Action-Reaction_Synthesis_CVPR_2024_paper.pdf) · [代码](https://github.com/liangxuy/ReGenNet)

将双人动作拆成发起者和回应者，用扩散模型生成回应。优先核查推理时是否只用当时可见信息。生成合理的双人运动尚不能检验“某次实测触碰额外改变了什么”。

### R50 · Liu、Chen、Yi（2025） · 在线全身反应

[Interactive Humanoid: Online Full Body Human Motion Reaction Synthesis with Social Affordance Forecasting and Canonicalization](https://doi.org/10.1109/3DV66043.2025.00136)

2025 International Conference on 3D Vision (3DV)，1440–1450 · [3DV 摘要](https://ieeexplore.ieee.org/document/11125624) · [作者页](https://yunzeliu.github.io/iHuman/)

引入人的动作、物体与交互关系，预测可能的后续动作。提示拿取对象也可能影响反应。可作纯运动信息对照，不能等同于实测接触输入或真机控制。

### R51 · Yoon、Wolfert、Kucherenko 等（2022） · 评价方法

[The GENEA Challenge 2022: A large evaluation of data-driven co-speech gesture generation](https://doi.org/10.1145/3536221.3558058)

Proceedings of the 2022 International Conference on Multimodal Interaction，736–747 · [ICMI 正文 §5–6](https://svito-zar.github.io/papers/yoon2022genea.pdf)

分别评估说话手势像人程度和与语音的匹配程度，采用配对错置降低动作质量对匹配评分的干扰。迁移时可固定动作、互换触前情境。此法在拍肩场景仍需验证。

### R52 · Okuda、Takahashi、Tsuichihara（2022） · 机器人受触

[Human Response to Humanoid Robot That Responds to Social Touch](https://doi.org/10.3390/app12189193)

Applied Sciences 12(18)，9193 · [期刊摘要](https://www.mdpi.com/2076-3417/12/18/9193)

人以不同方式触摸机器人，研究其回应对好感、安心感和继续互动意愿的影响。主观互动体验可以单列，不能直接作为真人行为相似度。

### A03 · McGinnis 等（2021） · The Journal of Academic Librarianship

[The library as a liminal space: Finding a seat of one's own](https://doi.org/10.1016/j.acalib.2020.102263) · [信息提取](Evidence/05-human.md#a03)

90% 的受访者会寻找特定座位类型。自报偏好不能给出机器人应保持的社交距离。


[回到目录](#modules)

<a id="m06"></a>

## 06　从触觉反馈到神经肌骨模型（运动神经科学、生物力学、计算神经科学）

### R53 · Johansson、Westling（1987） · 指端调力

[Signals in tactile afferents from the fingers eliciting adaptive motor responses during precision grip](https://doi.org/10.1007/BF00236210)

Experimental Brain Research 66(1)，141–154 · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/3582528/)

精细抓持中，微滑移引起触觉传入活动，随后握力与负载力的比值调整。关注输入、负载和主动握力的分离。指尖微滑与肩部轻拍的反应时间不可互换。

### R54 · Pruszynski、Johansson、Flanagan（2016） · 跨手触觉反馈

[A Rapid Tactile-Motor Reflex Automatically Guides Reaching toward Handheld Objects](https://doi.org/10.1016/j.cub.2016.01.027)

Current Biology 26(6)，788–792 · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/26898466/)

一手经杆件获得目标改变的触觉信息，另一只手迅速修正伸手轨迹。受刺激部位与响应部位可以不同。该触觉信息直接指示目标位移，社交拍肩未必有这种映射。

### R55 · Reschechtko、Pruszynski（2020） · 指令与早期反应

[Voluntary modification of rapid tactile-motor responses during reaching differs from its visuomotor counterpart](https://doi.org/10.1152/jn.00232.2020)

Journal of Neurophysiology 124(1)，284–294 · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/32584635/)

在要求反向修正时，对触觉和视觉变化的早期反应可调性不同。可见运动与早期肌肉活动分开考察，不宜把“没有转身”解释成“没有神经反应”。

### R56 · Dimitriou、Wolpert、Franklin（2013） · 运动阶段

[The Temporal Evolution of Feedback Gains Rapidly Update to Task Demands](https://doi.org/10.1523/JNEUROSCI.5669-12.2013)

Journal of Neuroscience 33(26)，10898–10909 · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/23804109/)

人伸向远近目标时，视觉运动反馈增益随运动进程变化。相似手位置可能对应不同剩余进度。可借鉴近远目标设计，视觉扰动的结果有待在触觉任务重测。

### R57 · Pruszynski、Omrani、Scott（2014） · 神经记录

[Goal-Dependent Modulation of Fast Feedback Responses in Primary Motor Cortex](https://doi.org/10.1523/JNEUROSCI.4520-13.2014)

The Journal of Neuroscience 34(13)，4608–4617 · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/24672006/)

两只猴在机械扰动下完成不同目标，初级运动皮层活动出现早期目标相关调节。支持把目标作为候选调节量，不能直接证明人类社交定向有相同通路。

### R58 · Crevecoeur、Thonnard、Lefèvre 等（2016） · 肩手协调

[Long-Latency Feedback Coordinates Upper-Limb and Hand Muscles during Object Manipulation Tasks](https://doi.org/10.1523/ENEURO.0129-15.2016)

eNeuro 3(1)，ENEURO.0129–15.2016 · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/27022624/)

人保持抓握同时应对上肢机械扰动，肩部与手部肌肉出现时间接近的目标相关反馈。给同步记录近端、远端活动和握力提供依据。手受力、肌电与可见运动应分别计时。

### R59 · Parziale、Marcelli（2024） · 神经机器人学综述

[Understanding upper-limb movements via neurocomputational models of the sensorimotor system and neurorobotics: where we stand](https://doi.org/10.1007/s10462-023-10694-y)

Artificial Intelligence Review 57(3)，73 · [上肢模型与实体实现](https://link.springer.com/article/10.1007/s10462-023-10694-y)

梳理上肢运动的神经计算模型及机器人实现。用作追踪脑区、回路、身体模型和验证任务的入口。具体性能回到原始实验。

### R60 · Stollenmaier、Ilg、Haeufle（2020） · 神经肌骨仿真

[Predicting Perturbed Human Arm Movements in a Neuro-Musculoskeletal Model to Investigate the Muscular Force Response](https://doi.org/10.3389/fbioe.2020.00308)

Frontiers in Bioengineering and Biotechnology 8，308 · [正文 §2–3](https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2020.00308/full)

比较神经肌骨模型与力矩驱动模型，讨论肌腱肌肉黏弹性对扰动后早期响应的贡献。先给被动机械效应单独的对照，模型估算的肌力不等于直接测量。

### R61 · Bruel、Bacha、Boehly 等（2025） · 脊髓与上位调节

[Role and modulation of various spinal pathways for human upper limb control in different gravity conditions](https://doi.org/10.1371/journal.pcbi.1012069)

PLOS Computational Biology 21(1)，e1012069 · [开放全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11737853/) · [模型仓库](https://github.com/AliceBrue/sc_modulation)

不同重力条件下分别调整上位指令或脊髓通路参数，温和变化时两类策略都可能复现目标轨迹。说明轨迹相近时应比较独立观测或新条件预测。研究对象是重力适应。

### R62 · Chacon、Wochner、Hammer 等（2025） · 肌梭反馈

[Closed-loop coupling of both physiological spindle model and spinal pathways for sensorimotor control of human center-out reaching](https://doi.org/10.3389/fncom.2025.1575630)

Frontiers in Computational Neuroscience 19，1575630 · [正文 §5](https://doi.org/10.3389/fncom.2025.1575630)

在伸手仿真中耦合肌梭与脊髓回路，考察负载变化。适合研究反馈连接强度与运动表现。肌梭提供本体感觉，不能把皮肤压力直接当作肌梭输入。

### R63 · Jiang、Bu、Zheng 等（2025） · 循环网络

[The roles of internal dynamics and proprioceptive feedback in motor cortex during movement execution](https://doi.org/10.1016/j.neucom.2025.129551)

Neurocomputing 629，129551 · [论文摘要](https://www.sciencedirect.com/science/article/abs/pii/S0925231225002231)

模拟手臂的本体反馈与运动皮层循环网络耦合，分别干扰内部动力学和回传信号。可借鉴逐项移除信息的检验，不把网络结构相似视为神经机制证据。

### R64 · Koseki、Hayashibe、Owaki（2026） · 机械反例

[Purely Mechanical Muscle Length Feedback Enables Embodied Reflexive Control in Musculoskeletal Robots](https://doi.org/10.1002/aisy.70590)

Advanced Intelligent Systems，e70590 · [正文 §3](https://advanced.onlinelibrary.wiley.com/doi/10.1002/aisy.70590)

肌骨机器人的机械长度反馈能产生反射样行为。检验类脑模型前要排除机械反馈也能解释的现象。该结构与电驱人形平台不同，不能照搬参数。

### R72 · Nakajima 等（2006） · Clinical Neurophysiology

[Location-specific and task-dependent modulation of cutaneous reflexes in intrinsic human hand muscles](https://doi.org/10.1016/j.clinph.2005.09.017) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/16376142/) · [信息提取](Evidence/06-feedback.md#r72)

在复合任务中，刺激拇指或食指引出的外展小指肌 E2 比单独外展小指时更强。不能据此规定机械轻拍反应时。

### R73 · Kasuga 等（2022） · Journal of Neurophysiology

[Integration of proprioceptive and visual feedback during online control of reaching](https://doi.org/10.1152/jn.00639.2020) · [论文全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC8794063/) · [Dryad 数据](https://doi.org/10.5061/dryad.b2rbnzsdf) · [信息提取](Evidence/06-feedback.md#r73)

实验一加入视觉没有显著增大肌肉响应幅度，但降低了方差。实验二两种扰动方向冲突时，视觉作用更明显。

### A06 · Mitsutake 等（2023） · Human Movement Science

[Effects of passive interpersonal light touch during walking on postural control responses: An exploratory study](https://doi.org/10.1016/j.humov.2022.103051) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/36587434/) · [信息提取](Evidence/06-feedback.md#a06)

轻触条件下步速增加、颈部摆动减小。持续接触引起的姿势调整与短促提醒有别。


[回到目录](#modules)

<a id="m07"></a>

## 07　从人的规律迁移到机器人（运动控制、生物力学、仿生机器人学）

### R65 · Cabibihan、El-Noamany、Ahmed 等（2022） · 人际握手

[Guidelines for Robot-to-Human Handshake From the Movement Nuances in Human-to-Human Handshake](https://doi.org/10.3389/frobt.2022.758519)

Frontiers in Robotics and AI 9，758519 · [正文与分期](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2022.758519/full)

同步记录力和位移，把握手分为伸手、接触、返回，并细分接触中的停顿。适合借鉴事件分段，双方预期配合的握手不能代替意外触碰。

### R66 · Shiomi、Zheng、Minato 等（2021） · 机器人主动触人

[Implementation and Evaluation of a Grip Behavior Model to Express Emotions for an Android Robot](https://doi.org/10.3389/frobt.2021.755150)

Frontiers in Robotics and AI 8，755150 · [模型与评估](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2021.755150/full)

用仿人机器人的抓握动作传达情绪，比较视频情节前后的触摸时机。可参考时机模型与体验评价，输入方向与受触回应相反。

### R67 · Döhring、Müller、Joch（2020） · 双人交接

[Grip-force modulation in human-to-human object handovers: effects of sensory and kinematic manipulations](https://doi.org/10.1038/s41598-020-79129-w)

Scientific Reports 10(1)，22381 · [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/33361768/)

操纵感觉可用性及接收者伸手速度，同步观察交接双方的握力。合作任务中应分开标注双方的力，不能用一方的压力推算另一方的主动指令。

### R68 · Niu、Luo、Chou 等（2021） · 类脑实体控制

[Neuromorphic Model of Reflex for Realtime Human-Like Compliant Control of Prosthetic Hand](https://doi.org/10.1007/s10439-020-02596-9)

Annals of Biomedical Engineering 49(2)，673–688 · [论文与实验](https://link.springer.com/article/10.1007/s10439-020-02596-9)

将运动神经元、肌梭和肌肉模型用于假手顺应控制，测握持和刚度等输出。适合作为第二阶段实体案例，无法据此证明拍肩后转向的机制。

### R69 · Chan、Parker、Van der Loos 等（2013） · 人类规律迁移

[A human-inspired object handover controller](https://doi.org/10.1177/0278364913488806)

The International Journal of Robotics Research 32(8)，971–983 · [期刊摘要](https://journals.sagepub.com/doi/10.1177/0278364913488806)

在 PR2 上比较四种物体交接控制器，考察拟人表现与人的偏好。说明“从人提取规律、迁移并做用户评价”已有先例，贡献需要落在具体条件与比较上。

### R70 · 杨天昊、李云开、王雅昕 等（2022） · 国内输入基线

[服务机器人的触觉手势识别](https://doi.org/10.13973/j.cnki.robot.210045)

机器人 44(3)，310–320 · [《机器人》题录与摘要](https://robot.sia.cn/cn/article/doi/10.13973/j.cnki.robot.210045?viewType=HTML) · [原文式 4 和表 2](https://robot.sia.cn/cn/article/pdf/preview/10.13973/j.cnki.robot.210045.pdf)

15 位被试、10 类手势，比较被试内和跨被试分类。可用来说明输入识别和跨人检验，分类准确率不能当作拟人回应质量。


[回到目录](#modules)

<a id="m08"></a>

## 08　六家企业的能力边界（机器人系统工程、触觉感知、人机交互）

| 编号 | 资源及来源 | 可查内容 |
|---|---|---|
| [E01](Evidence/08-industry.md#e01) | [傅利叶 FOURIER · GR-3](https://fftai.com/en/grx/gr3) | 傅利叶 GR-3 怎样把身体接触表现为可感知的社交回应？ |
| [E02](Evidence/08-industry.md#e02) | [帕西尼 PAXINI · GEN4](https://www.paxini.com/cn/ax/gen4) | 帕西尼第四代触觉模组能给出哪些接触维度？ |
| [E03](Evidence/08-industry.md#e03) | [宇树 Unitree · G1](https://www.unitree.com/mobile/g1/) | 宇树 G1 是否能直接重现人拍肩后的独立转头？ |
| [E04](Evidence/08-industry.md#e04) | [AIRSKIN · 压敏软垫](https://airskin.io/airskin-technology/) | AIRSKIN 怎样把碰撞检测转为工业保护信号？ |
| [E05](Evidence/08-industry.md#e05) | [NVIDIA · SONIC 模型卡](https://github.com/NVlabs/GR00T-WholeBodyControl/blob/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda/docs/source/model_card.md) | NVIDIA SONIC 接收多长时间的未来动作参考？ |
| [E06](Evidence/08-industry.md#e06) | [Meta FAIR · Sparsh](https://ai.meta.com/blog/fair-robotics-open-source/) | Meta FAIR 能否用视觉式触觉预训练降低标注成本？ |

[回到目录](#modules)

<a id="m09"></a>

## 09　十三个仓库的可复用部分（机器人软件工程、机器学习、计算机仿真）

| 编号 | 资源及来源 | 可查内容 |
|---|---|---|
| [G01](Evidence/09-repos.md#g01) | [robotology/react-control](https://github.com/robotology/react-control/tree/45dc7b9c180a372c4fecf9df4b969b4142cd16f0) | 能否借用 iCub 的反应式到达控制？ |
| [G02](Evidence/09-repos.md#g02) | [empriselab/CushSense](https://github.com/empriselab/CushSense/tree/f189f77dc55b8b1ae1d677506ff52c204489f2be) | 怎样从不同织物单元的读数得到可比较的物理量？ |
| [G03](Evidence/09-repos.md#g03) | [dakaraisc/VR-gesture-dataset](https://github.com/dakaraisc/VR-gesture-dataset/tree/6a085048c281d0ee6616d2151eb4bb8d18cdfc92) | 怎样在虚拟环境中重建手与受触表面的相对位置？ |
| [G04](Evidence/09-repos.md#g04) | [unitreerobotics/unitree_ros](https://github.com/unitreerobotics/unitree_ros/tree/743b282fe037feace1e4a4b7e3439fbbdb16c4b6) | 能否从公开描述核实 G1 的关节能力？ |
| [G05](Evidence/09-repos.md#g05) | [NVlabs/GR00T-WholeBodyControl](https://github.com/NVlabs/GR00T-WholeBodyControl/tree/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda) | 能否将生成的反应交给现有全身跟踪器？ |
| [G06](Evidence/09-repos.md#g06) | [liangxuy/Inter-X](https://github.com/liangxuy/Inter-X/tree/7902f35e93312b7d0577a801f270862501485bb6) | 能否获取带双方角色和顺序的双人动捕？ |
| [G07](Evidence/09-repos.md#g07) | [tr3e/InterGen](https://github.com/tr3e/InterGen/tree/b1750df4a859443b8a69329f759ce3a7503ae179) | 能否借 InterHuman 丰富双人动作原语？ |
| [G08](Evidence/09-repos.md#g08) | [YanjieZe/GMR](https://github.com/YanjieZe/GMR/tree/25f56db79ac411258b377b6d4ccba0c8ff3372ac) | 怎样把人的关节运动转成 G1 能执行的动作？ |
| [G09](Evidence/09-repos.md#g09) | [HybridRobotics/supermimic](https://github.com/HybridRobotics/supermimic/tree/d6544542d7fccca325658216f9fc786d1cb52931) | 能否低成本训练自己的动作跟踪策略？ |
| [G10](Evidence/09-repos.md#g10) | [facebookresearch/sparsh](https://github.com/facebookresearch/sparsh/tree/fee6a05a97330eca014b59c71ac41596fe3974a7) | 能否复用触觉图像特征及其下游评估套件？ |
| [G11](Evidence/09-repos.md#g11) | [MyoHub/myosuite](https://github.com/MyoHub/myosuite/tree/16bee1a93a33f373337ac42a144f9ec944d9c4cc) | 怎样先在仿真中研究肌肉、姿态和负载对行为的影响？ |
| [G12](Evidence/09-repos.md#g12) | [clear-nus/TactileSGNet](https://github.com/clear-nus/TactileSGNet/tree/f224d3878d165dd2525c7664582ef7449bf0c689) | 事件式触觉能否按邻接结构编码再分类？ |
| [G13](Evidence/09-repos.md#g13) | [robotology/peripersonal-space](https://github.com/robotology/peripersonal-space/tree/d3cf9768d29293c271441ba6e9a80e821f733bdc) | 能否利用接近过程预测接触将发生在哪里？ |

[回到目录](#modules)

<a id="m10"></a>

## 10　配套数据、模型与补充实现（数据科学、计算神经科学、机器人学）

| 编号 | 资源及来源 | 可查内容 |
|---|---|---|
| [X01](Evidence/10-assets.md#x01) | [GenTact Toolbox · 任务相关布点与设计工具](https://github.com/HIRO-group/GenTact/tree/1204fa5f9918140802c27e4878644a86340d99a7) | 接触频率和空间邻近能否指导皮肤设计？ |
| [X02](Evidence/10-assets.md#x02) | [ReGenNet · 响应生成与评测代码](https://github.com/liangxuy/ReGenNet/tree/062755bec91093fbe21d69d5134dfa1d5c937649) | R49 的动作反应扩散模型有无可运行入口？ |
| [X03](Evidence/10-assets.md#x03) | [sc_modulation · 上位与脊髓调节](https://github.com/AliceBrue/sc_modulation/tree/213709bfe8677b3d2eea4bfa1d1306baabd009fc) | R61 的神经肌骨模型可从哪里开始核对？ |
| [X04](Evidence/10-assets.md#x04) | [Nociceptive-Reflexes · 问卷与反射代码](https://github.com/Humanoids-CTU/Nociceptive-Reflexes/tree/9b386ba9396f55048ced2fa077f87a71441f9b4c) | R01 能否从作者问卷核对四项偏好并查看回撤实现？ |
| [X05](Evidence/10-assets.md#x05) | [Affective_touch · iCub 情感触摸数据与采集](https://github.com/qiaoqiao2323/Affective_touch/tree/6a99978c1590c6924dab2c3bfbd0f768a8d96a0d) | R21 能否直接利用人的触摸行为特征？ |
| [X06](Evidence/10-assets.md#x06) | [NI-skins · 分层触觉阵列](https://github.com/jioy/NI-skins/tree/351ee0bddfb89338a02f9348e21afcdb250b5aee) | R16 的分层皮肤有没有数据和训练实现？ |
| [X07](Evidence/10-assets.md#x07) | [CoST · 假臂压力原始数据](https://doi.org/10.4121/uuid:5ef62345-3b3e-479c-8e1d-c922748c9b29) | 能否先用真实压力帧搭建接触特征流程？ |
| [X08](Evidence/10-assets.md#x08) | [EmArm · 意图识别数据](https://doi.org/10.6084/m9.figshare.30360328) | EmArm 的人类意图识别数据能否直接打开？ |
| [X09](Evidence/10-assets.md#x09) | [BONES-SEED · 人体动作与机器人参考](https://huggingface.co/datasets/bones-studio/seed) | SONIC 的人体动作训练资源能否支撑我们的运动原语库？ |
| [X10](Evidence/10-assets.md#x10) | [GENEA 2022 · 评分、刺激与分析](https://doi.org/10.5281/zenodo.6940057) | R51 的匹配评分能否不重新招募评价者就复核？ |
| [X11](Evidence/10-assets.md#x11) | [DaRUS · arm26 肌梭闭环模型](https://doi.org/10.18419/DARUS-4765) | 如何定位 R62 的专用模型而不只找到基础模拟器？ |
| [X12](Evidence/10-assets.md#x12) | [mjlab_research · SuperMimic 依赖](https://github.com/HybridRobotics/mjlab_research/tree/379c55e88b1dec73f93943e524a879b2ebbf45c5) | G09 依赖的研究版环境是否有公开源？ |
| [X13](Evidence/10-assets.md#x13) | [Dryad · Kasuga 在线伸手运动学与肌电](https://doi.org/10.5061/dryad.b2rbnzsdf) | 没有自采数据时可以从何处查找同一扰动的运动与肌电？ |
| [X14](Evidence/10-assets.md#x14) | [Hugging Face · Uni-VLaT 机器人示范](https://huggingface.co/datasets/landauros/Uni-VLaT) | 能否用已发布的全身触觉与动作记录检查机器人输入格式？ |

[回到目录](#modules)
