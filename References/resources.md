# 企业、公开代码与数据入口

**2026-12-25 补充核查**　[企业逐项说明](Evidence/08-industry.md) · [代码、权重和许可](Evidence/09-repos.md) · [另外 14 组数据与模型](Evidence/10-assets.md) · [复算记录](Evidence/checks.md)。下表保留首轮 GitHub 自动识别的仓库标记。具体文件、权重和数据授权请同时看新版卡片与各自的许可原文。

2026-12-23 · [项目入口](../README.md) · [文献编号](reading-list.md)

## 从同一次触碰看六种产品或研究定位

假设有人从侧面碰到机器人的前臂。下表按系统能回答的问题选样，引用企业自述、官方模型文件与研究项目，不据此比较市场份额或安全等级。

| 企业与一手资料 | 可以观察到的能力 | 需要我们另行回答的问题 |
| --- | --- | --- |
| 中国 · [傅利叶 GR-3](https://fftai.com/en/grx/gr3) | 官网介绍 31 个分布式压力传感器和配合表情的触摸回应。与社交触碰最接近。 | 怎样把相同输入下的动作偏好与面部表情、语音的影响拆开？ |
| 中国 · [帕西尼多维触觉模组](https://www.paxini.com/cn/ax/gen4) | 触觉模组与多维读出。 | 哪些通道能被读取、如何标定、曲面安装后是否仍然可靠？不能用芯片参数代表整臂性能。 |
| 中国 · [宇树 G1](https://www.unitree.com/mobile/g1/) 及 [29 自由度模型](https://github.com/unitreerobotics/unitree_ros/blob/743b282fe037feace1e4a4b7e3439fbbdb16c4b6/robots/g1_description/g1_29dof.urdf) | 机器人执行载体。模型中头随躯干，腰部有偏航自由度。 | 能执行哪些局部反应？上肢动作是否被底层姿态保持抵消？ |
| 奥地利 · [AIRSKIN](https://airskin.io/airskin-technology/) | 软气压垫用于碰撞检测，体现接触触发保护的工业需求。 | 保护优先时是否需要中止当前任务？工业防碰撞性能不能当作社交回应评分。 |
| 美国 · [NVIDIA SONIC](https://github.com/NVlabs/GR00T-WholeBodyControl/blob/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda/docs/source/model_card.md) | 给定动作参考的全身跟踪，有不同参考前瞻配置。 | 当前时刻能提供多少未来参考？指令何时变成可观测运动？ |
| 美国 · [Meta FAIR 触觉研究](https://ai.meta.com/blog/fair-robotics-open-source/) | Sparsh 尝试跨视觉式触觉传感器学习表征。 | 预训练表征适用哪种传感器？小样本压力阵列实验仍应保留简单统计基线。 |

**选型顺序建议。** 先向硬件组核对可用部位、单元间距、实际输出量、有效采样间隔和时间戳，再决定要不要增加传感器。以上企业仅为方向参照，尚未做采购或实机可用性判断。

## 13 个 GitHub 项目

优先看 G01–G05。链接分别指向仓库首页及查阅时的默认分支提交。许可栏是 GitHub 返回的仓库级标记，未识别或 NOASSERTION 需要人工核对。公开访问、代码复用、数据下载、模型权重和再分发的授权各自独立。本轮只查公开说明与元数据，未训练、部署或验证兼容性。

| 编号 | 仓库 | 建议先看什么 | 快照与许可标记 |
| --- | --- | --- | --- |
| G01 | [robotology/react-control](https://github.com/robotology/react-control) | 读 iCub 的触觉与避障约束接入方式。可迁移思路，须重新适配本体与控制栈。R04 | [45dc7b9c](https://github.com/robotology/react-control/tree/45dc7b9c180a372c4fecf9df4b969b4142cd16f0) · GPL-2.0 |
| G02 | [empriselab/CushSense](https://github.com/empriselab/CushSense) | 全臂织物皮肤。先看逐单元标定、采集与原始读数，别把不同单元的原始值视作同一量纲。R17 | [f189f77d](https://github.com/empriselab/CushSense/tree/f189f77dc55b8b1ae1d677506ff52c204489f2be) · 未识别 |
| G03 | [dakaraisc/VR-gesture-dataset](https://github.com/dakaraisc/VR-gesture-dataset) | 核对手部几何、机器人网格、采样与缺失试次，可做虚拟分区降采样。R22 | [6a085048](https://github.com/dakaraisc/VR-gesture-dataset/tree/6a085048c281d0ee6616d2151eb4bb8d18cdfc92) · 未识别 |
| G04 | [unitreerobotics/unitree_ros](https://github.com/unitreerobotics/unitree_ros) | 核对关节树、连杆和碰撞几何。具体装机版本及可控接口要另行确认。 | [743b282f](https://github.com/unitreerobotics/unitree_ros/tree/743b282fe037feace1e4a4b7e3439fbbdb16c4b6) · BSD-3-Clause |
| G05 | [NVlabs/GR00T-WholeBodyControl](https://github.com/NVlabs/GR00T-WholeBodyControl) | SONIC 模型卡、参考表示与跟踪接口。预生成原语和在线动作块分别检查。R26 | [1e1ec4f5](https://github.com/NVlabs/GR00T-WholeBodyControl/tree/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda) · NOASSERTION |
| G06 | [liangxuy/Inter-X](https://github.com/liangxuy/Inter-X) | 双人动作、交互次序与关系标注。数据需按项目说明申请，不能直接用作真实压力标签。R24 | [7902f35e](https://github.com/liangxuy/Inter-X/tree/7902f35e93312b7d0577a801f270862501485bb6) · NOASSERTION |
| G07 | [tr3e/InterGen](https://github.com/tr3e/InterGen) | InterHuman 双人动作和文本，适合筛选候选反应。数据页说明有非商业和署名等条件。 | [b1750df4](https://github.com/tr3e/InterGen/tree/b1750df4a859443b8a69329f759ce3a7503ae179) · 未识别 |
| G08 | [YanjieZe/GMR](https://github.com/YanjieZe/GMR) | General Motion Retargeting，人体至机器人动作重定向。重定向之后要重新检查接触点与时序。 | [25f56db7](https://github.com/YanjieZe/GMR/tree/25f56db79ac411258b377b6d4ccba0c8ff3372ac) · MIT |
| G09 | [HybridRobotics/supermimic](https://github.com/HybridRobotics/supermimic) | 以可微模型训练跟踪器，说明中还依赖 mjlab_research。先看适配代价。R27 | [d6544542](https://github.com/HybridRobotics/supermimic/tree/d6544542d7fccca325658216f9fc786d1cb52931) · Apache-2.0 |
| G10 | [facebookresearch/sparsh](https://github.com/facebookresearch/sparsh) | 视觉式触觉表征的预训练思路。仓库已归档，压力阵列与视触觉图像的输入不同。 | [fee6a05a](https://github.com/facebookresearch/sparsh/tree/fee6a05a97330eca014b59c71ac41596fe3974a7) · NOASSERTION |
| G11 | [MyoHub/myosuite](https://github.com/MyoHub/myosuite) | 肌肉骨骼仿真和运动控制任务。可检验动作与施力的不同约束，不能替代人体实测。R31、R33 | [16bee1a9](https://github.com/MyoHub/myosuite/tree/16bee1a93a33f373337ac42a144f9ec944d9c4cc) · Apache-2.0 |
| G12 | [clear-nus/TactileSGNet](https://github.com/clear-nus/TactileSGNet) | 事件触觉的脉冲图网络。原任务是物体识别，可借鉴输入编码，不能直接当作反射策略。 | [f224d387](https://github.com/clear-nus/TactileSGNet/tree/f224d3878d165dd2525c7664582ef7449bf0c689) · 未识别 |
| G13 | [robotology/peripersonal-space](https://github.com/robotology/peripersonal-space) | iCub 近体空间表征。研究触前视觉预测和触后皮肤确认的互补关系。R04 | [d3cf9768](https://github.com/robotology/peripersonal-space/tree/d3cf9768d29293c271441ba6e9a80e821f733bdc) · GPL-2.0 |

## 数据真正能配成什么对

| 资源 | 直接观察或提供 | 能承担的工作 | 缺少的关键量 |
| --- | --- | --- | --- |
| [CoST 原始数据页](https://doi.org/10.4121/uuid:5ef62345-3b3e-479c-8e1d-c922748c9b29) · R20 | 假臂上的压力阵列记录，7,805 个手势样本，14 类 | 测试手势混淆、时序特征与跨人识别 | 受触人如何动 |
| G03 · R22 | 虚拟现实中手与机器人几何、交互类型 | 在购买皮肤前估计常触区域及虚拟分区 | 真机压力、真实触觉信号与执行效果 |
| G06、G07 · R24 | 双人动作、文本或交互标注 | 候选受触片段和动作先验 | 真实皮肤读数、准确刺激起点和非预期反射证据 |
| [ThorArena](https://arxiv.org/abs/2607.06052) · R28 | 论文报告同步人体动作与双手施力 | 借鉴运动与力的对齐方法、仿真回放评价 | 受触部位的分布式接触与肌肉机制 |
| 项目拟自建的小规模配对记录 | 同步接触、初始姿态、可观测反应及试次有效性 | 补齐同一事件下的输入输出，保留无反应和多种合理反应 | 尚未采集。人参与前由团队核对伦理、同意和数据使用范围 |

不要把不同人的压力记录与动捕片段随机拼成实测对。由网格距离、速度或穿透量推断的事件仅作候选或弱标签。真实试次、人工脚本和合成数据分开存放、分开报告。

## 新增数据入口

- [X13 · 人体运动学与肌电](Evidence/10-assets.md#x13) 对应 R73，支持伸手扰动分析。
- [X14 · Uni-VLaT 机器人示范](Evidence/10-assets.md#x14) 对应 A07，支持触觉与动作记录检查。

## 两个容易漏掉的版本细节

- [G1 模型](https://github.com/unitreerobotics/unitree_ros/blob/743b282fe037feace1e4a4b7e3439fbbdb16c4b6/robots/g1_description/g1_29dof.urdf)的 `head_joint` 为 `fixed`，父连杆是 `torso_link`。`waist_yaw_joint` 为 `revolute`。若实机相同，拍肩后的“转向”可测躯干朝向变化，不能称为独立转头。也可优先选前臂回撤以减少躯干控制干扰。
- [SONIC 模型卡](https://github.com/NVlabs/GR00T-WholeBodyControl/blob/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda/docs/source/model_card.md)中，默认版 SMPL 参考为约 200 ms 前瞻，低延迟版为约 80 ms。前瞻指需要提供的参考时间范围。预生成轨迹可立即提供未来帧，在线生成可能需要缓存或预测。两者都要另测传感、决策、排队及执行器响应。
