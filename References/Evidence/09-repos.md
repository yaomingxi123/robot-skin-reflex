# 09　十三个仓库的可复用部分

[总索引](README.md) · [项目结论](../../Research/07-synthesis.md) · [抽查记录](checks.md) · 2026-12-25

## 本组结论

**已有进展**　[G02](09-repos.md#g02)、[G03](09-repos.md#g03) 解决输入和几何，[G06](09-repos.md#g06)–[G08](09-repos.md#g08) 解决候选动作与重定向，[G04](09-repos.md#g04)、[G05](09-repos.md#g05) 解决本体与跟踪。[G01](09-repos.md#g01)、[G13](09-repos.md#g13) 是 iCub 参照。

**可以借用**　先用 [G04](09-repos.md#g04) 检查动作幅度，再用自有动作接 [G08](09-repos.md#g08) 和 [G05](09-repos.md#g05)。没有双人数据授权时，保留自采或手工原语。[G09](09-repos.md#g09)–[G12](09-repos.md#g12) 可延后。

**仍缺证据**　代码许可、数据许可、检查点与硬件兼容性分开验收。能找到仓库还不足以复训论文。

[G01](#g01) · [G02](#g02) · [G03](#g03) · [G04](#g04) · [G05](#g05) · [G06](#g06) · [G07](#g07) · [G08](#g08) · [G09](#g09) · [G10](#g10) · [G11](#g11) · [G12](#g12) · [G13](#g13)

> 原式为节选或同义改写。测量定义、项目建议另标。复现判断只针对指明的环节，“未核到”不等于没有。

## G01

**robotology/react-control**

GitHub · 快照 45dc7b9c · 仓库快照 · [固定版本](https://github.com/robotology/react-control/tree/45dc7b9c180a372c4fecf9df4b969b4142cd16f0) · [当前仓库](https://github.com/robotology/react-control)

**问题与目标**　能否借用 iCub 的反应式到达控制？

**公式与方法 · 指标、流程或无独立方程**　README、[R04](01-response.md#r04) 式 3 · J(q)q̇=ν−λ，q 和 q̇ 为关节角及角速度，J 为雅可比，ν 为目标空间速度，λ 为松弛。

**成果与边界**　reactController 处理到达控制，来自感知模块的障碍信息须另接入。

- **数据**　未核到完整重放日志。
- **代码、模型与许可**　GPL-2.0，依赖 iCub、YARP 与 [G13](09-repos.md#g13)，非学习权重。
- **复现范围 · 部分**　有可用的部分材料。完整实验仍缺适配、授权、日志或权重。

**本项目怎么用**　抽取目标速度和障碍约束接口，先用录制轨迹离线验算。

[回到本组](#本组结论) · [总索引](README.md)

## G02

**empriselab/CushSense**

GitHub · 快照 f189f77d · 仓库快照 · [固定版本](https://github.com/empriselab/CushSense/tree/f189f77dc55b8b1ae1d677506ff52c204489f2be) · [当前仓库](https://github.com/empriselab/CushSense) · [文件定位](https://github.com/empriselab/CushSense/blob/f189f77dc55b8b1ae1d677506ff52c204489f2be/wholearm_skin_ros/scripts/calibration.py)

**问题与目标**　怎样从不同织物单元的读数得到可比较的物理量？

**公式与方法 · 代码运算**　标定脚本 · y=Σₖaₖxᵏ，k 从 0 至 3 或 5，x 为脚本 ft 参考值，y 为 skin 通道读数，aₖ 为拟合系数。反求力时要另验可逆区间。

**成果与边界**　目录含 Arduino、ROS 读出、拟合和坐标显示。代码区分原始与已标定消息。

- **数据**　有采集脚本，需本机重新获取成对数据。
- **代码、模型与许可**　未核到仓库级使用许可及可直接替换的标定权重。
- **复现范围 · 部分**　有可用的部分材料。完整实验仍缺适配、授权、日志或权重。

**本项目怎么用**　不要把拟合方向弄反。分别保留原值、标定版本、误差和饱和范围。

[回到本组](#本组结论) · [总索引](README.md)

## G03

**dakaraisc/VR-gesture-dataset**

GitHub · 快照 6a085048 · 仓库快照 · [固定版本](https://github.com/dakaraisc/VR-gesture-dataset/tree/6a085048c281d0ee6616d2151eb4bb8d18cdfc92) · [当前仓库](https://github.com/dakaraisc/VR-gesture-dataset)

**问题与目标**　怎样在虚拟环境中重建手与受触表面的相对位置？

**公式与方法 · 方法概括或项目改写**　README、manifest · 齐次坐标变换 p局=T⁻¹p世界。p 为同一点在两系的坐标，T 为局部到世界的位姿矩阵，此为使用数据的换算。

**成果与边界**　清单包含手势、帧数和姿态抖动等。手臂 18 份、躯干 17 份，部分缺 grab。

- **数据**　仓库有 Parquet、网格、JSON 清单。只核清单，未解析全部帧。
- **代码、模型与许可**　含可视化工具，未确认明确许可和作者训练权重。
- **复现范围 · 部分**　有可用的部分材料。完整实验仍缺适配、授权、日志或权重。

**本项目怎么用**　用于查几何与标签覆盖，对无 grab 的人员不能按八类齐全计算。

[回到本组](#本组结论) · [总索引](README.md)

## G04

**unitreerobotics/unitree_ros**

GitHub · 快照 743b282f · 仓库快照 · [固定版本](https://github.com/unitreerobotics/unitree_ros/tree/743b282fe037feace1e4a4b7e3439fbbdb16c4b6) · [当前仓库](https://github.com/unitreerobotics/unitree_ros)

**问题与目标**　能否从公开描述核实 G1 的关节能力？

**公式与方法 · 指标、流程或无独立方程**　URDF · 固定关节的相对变换恒定，旋转关节由关节变量改变。该文件只描述机构。

**成果与边界**　已查 g1_29dof.urdf 的头部固定与腰部偏航定义。

- **数据**　含模型和几何，不含人体动作。
- **代码、模型与许可**　仓库标记 BSD-3-Clause，模型资产条款另查，无学习权重。
- **复现范围 · 可算**　可直接核查表、文件或结构。只限卡中指明的结果。

**本项目怎么用**　先按模型做关节可达筛查，实机型号、底层限幅和实际速度另测。

[回到本组](#本组结论) · [总索引](README.md)

## G05

**NVlabs/GR00T-WholeBodyControl**

GitHub · 快照 1e1ec4f5 · 仓库快照 · [固定版本](https://github.com/NVlabs/GR00T-WholeBodyControl/tree/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda) · [当前仓库](https://github.com/NVlabs/GR00T-WholeBodyControl) · [模型卡](https://github.com/NVlabs/GR00T-WholeBodyControl/blob/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda/docs/source/model_card.md) · [权重](https://huggingface.co/nvidia/GEAR-SONIC)

**问题与目标**　能否将生成的反应交给现有全身跟踪器？

**公式与方法 · 指标、流程或无独立方程**　模型卡、[R26](03-motion.md#r26) · 编码参考与当前状态，解码关节目标。ONNX、观测配置与参考表示必须匹配，前瞻换算见 [E05](08-industry.md#e05)。

**成果与边界**　提供默认、低延迟和 v1.1 模型及训练和部署说明。

- **数据**　部分训练语料见 [X09](10-assets.md#x09)，完整数据和训练算力未核齐。
- **代码、模型与许可**　源代码 Apache-2.0，权重 NVIDIA Open Model License，提供模型文件入口。
- **复现范围 · 部分**　有可用的部分材料。完整实验仍缺适配、授权、日志或权重。

**本项目怎么用**　先选一版回放固定参考，测定向误差与首次运动。升版须复核参考坐标系。

[回到本组](#本组结论) · [总索引](README.md)

## G06

**liangxuy/Inter-X**

GitHub · 快照 7902f35e · 仓库快照 · [固定版本](https://github.com/liangxuy/Inter-X/tree/7902f35e93312b7d0577a801f270862501485bb6) · [当前仓库](https://github.com/liangxuy/Inter-X) · [条款](https://github.com/liangxuy/Inter-X/blob/7902f35e93312b7d0577a801f270862501485bb6/LICENSE)

**问题与目标**　能否获取带双方角色和顺序的双人动捕？

**公式与方法 · 指标、流程或无独立方程**　README、数据许可 · 角色次序、骨架和文本是不同标签，不含接触压力真值。

**成果与边界**　Inter-X 提供申请途径、可视化及文本到动作代码和检查点，动作类别到动作的发布状态需另查。

- **数据**　按人授权，限非商业科学研究，禁止将原数据放入团队仓库。标注另有 CC BY-NC-SA 4.0 说明。
- **代码、模型与许可**　依赖 SMPL-X 等独立材料，文本模型非受触模型。
- **复现范围 · 条件**　关键数据、模型或环境须申请、接受条款或另行取得。

**本项目怎么用**　先人工查约定动作与自发动作能否区分，输出合规的汇总统计。

[回到本组](#本组结论) · [总索引](README.md)

## G07

**tr3e/InterGen**

GitHub · 快照 b1750df4 · 仓库快照 · [固定版本](https://github.com/tr3e/InterGen/tree/b1750df4a859443b8a69329f759ce3a7503ae179) · [当前仓库](https://github.com/tr3e/InterGen)

**问题与目标**　能否借 InterHuman 丰富双人动作原语？

**公式与方法 · 指标、流程或无独立方程**　README · 用语言条件生成双方动作，任务没有给出真实接触传感算式。

**成果与边界**　提供 InterHuman、文本描述、推理和检查点下载说明。

- **数据**　作者说明 CC BY-NC-SA 4.0，外部下载未逐包验证。
- **代码、模型与许可**　代码和模型按页内条款及依赖分别核查。
- **复现范围 · 条件**　关键数据、模型或环境须申请、接受条款或另行取得。

**本项目怎么用**　用来找协作、挥手等动作形态。只给受触者生成回应时要限制对另一方未来轨迹的访问。

[回到本组](#本组结论) · [总索引](README.md)

## G08

**YanjieZe/GMR**

GitHub · 快照 25f56db7 · 仓库快照 · [固定版本](https://github.com/YanjieZe/GMR/tree/25f56db79ac411258b377b6d4ccba0c8ff3372ac) · [当前仓库](https://github.com/YanjieZe/GMR) · [文件定位](https://github.com/YanjieZe/GMR/blob/25f56db79ac411258b377b6d4ccba0c8ff3372ac/general_motion_retargeting/motion_retarget.py)

**问题与目标**　怎样把人的关节运动转成 G1 能执行的动作？

**公式与方法 · 代码运算**　motion_retarget.py · 每次逆运动学求速度 v 后调用关节流形积分 q后=Integrate(q前,v,Δt)，q 是构型，Δt 是步长，浮动基座不能简单相加。

**成果与边界**　GMR 支持多种动捕格式和机体映射，提供离线通道。

- **数据**　人体骨架、SMPL-X 模型、机器人资产另备。
- **代码、模型与许可**　代码 MIT，主要是运动学求解，非预训练策略。
- **复现范围 · 部分**　有可用的部分材料。完整实验仍缺适配、授权、日志或权重。

**本项目怎么用**　比较重定向前后身体部位起动差、偏航幅度和手端漂移，记录不可达率。

[回到本组](#本组结论) · [总索引](README.md)

## G09

**HybridRobotics/supermimic**

GitHub · 快照 d6544542 · 仓库快照 · [固定版本](https://github.com/HybridRobotics/supermimic/tree/d6544542d7fccca325658216f9fc786d1cb52931) · [当前仓库](https://github.com/HybridRobotics/supermimic) · [文件定位](https://github.com/HybridRobotics/supermimic/blob/d6544542d7fccca325658216f9fc786d1cb52931/src/supermimic/models.py)

**问题与目标**　能否低成本训练自己的动作跟踪策略？

**公式与方法 · 代码运算**　models.py 与 [R27](03-motion.md#r27) · 可微模型从状态表示、动作和辅助状态预测下一步。仓库里潜变量约束为 w·mean[(z−z参考)²]，w 是权重，z 为当前潜变量。区别于 [R27](03-motion.md#r27) 世界模型损失。

**成果与边界**　SuperMimic 有训练与回放入口，依赖 [X12](10-assets.md#x12)。

- **数据**　需另备参考运动和训练过程产生的仿真样本。
- **代码、模型与许可**　Apache-2.0，未在核查的主树确认可直接部署的同版策略文件。
- **复现范围 · 部分**　有可用的部分材料。完整实验仍缺适配、授权、日志或权重。

**本项目怎么用**　只有现有跟踪器形成稳定瓶颈时才比较重训成本。

[回到本组](#本组结论) · [总索引](README.md)

## G10

**facebookresearch/sparsh**

GitHub · 快照 fee6a05a · 仓库快照 · [固定版本](https://github.com/facebookresearch/sparsh/tree/fee6a05a97330eca014b59c71ac41596fe3974a7) · [当前仓库](https://github.com/facebookresearch/sparsh) · [模型集合](https://huggingface.co/collections/facebook/sparsh-67167ce57566196a4526c328) · [文件定位](https://github.com/facebookresearch/sparsh/blob/fee6a05a97330eca014b59c71ac41596fe3974a7/LICENSE.md)

**问题与目标**　能否复用触觉图像特征及其下游评估套件？

**公式与方法 · 指标、流程或无独立方程**　README 和 LICENSE.md · 自监督编码器从视触觉图像抽取特征，骨干与预测头的功能不同。

**成果与边界**　提供多种预训练骨干、任务配置和 TacBench 相关工具。

- **数据**　Hugging Face 集合有模型、数据，条款按条目核对。
- **代码、模型与许可**　仓库许可 CC BY-NC 4.0，已归档，需固定依赖。
- **复现范围 · 部分**　有可用的部分材料。完整实验仍缺适配、授权、日志或权重。

**本项目怎么用**　只在输入兼容时比较冻结骨干和简单特征，避免把下游指标直接搬用。

[回到本组](#本组结论) · [总索引](README.md)

## G11

**MyoHub/myosuite**

GitHub · 快照 16bee1a9 · 仓库快照 · [固定版本](https://github.com/MyoHub/myosuite/tree/16bee1a93a33f373337ac42a144f9ec944d9c4cc) · [当前仓库](https://github.com/MyoHub/myosuite)

**问题与目标**　怎样先在仿真中研究肌肉、姿态和负载对行为的影响？

**公式与方法 · 指标、流程或无独立方程**　MyoSuite 环境接口 · 状态随激励和环境步进，奖励、动作维数和观测由任务定义。没有与真人等同的统一反馈模型。

**成果与边界**　有肌骨模型和任务环境，版本间存在模型、观测和环境变更。

- **数据**　仿真轨迹可生成，无本项目真实拍肩数据。
- **代码、模型与许可**　仓库 Apache-2.0，需核外部模型许可与版本，非现成受触策略。
- **复现范围 · 部分**　有可用的部分材料。完整实验仍缺适配、授权、日志或权重。

**本项目怎么用**　二期做固定增益与状态依赖控制对照，保留原环境编号和扰动序列。

[回到本组](#本组结论) · [总索引](README.md)

## G12

**clear-nus/TactileSGNet**

GitHub · 快照 f224d387 · 仓库快照 · [固定版本](https://github.com/clear-nus/TactileSGNet/tree/f224d3878d165dd2525c7664582ef7449bf0c689) · [当前仓库](https://github.com/clear-nus/TactileSGNet) · [文件定位](https://github.com/clear-nus/TactileSGNet/blob/f224d3878d165dd2525c7664582ef7449bf0c689/tactileSGNet.py)

**问题与目标**　事件式触觉能否按邻接结构编码再分类？

**公式与方法 · 代码运算**　tactileSGNet.py · mₜ=λmₜ₋₁(1−sₜ₋₁)+Op(xₜ,E)，m 是膜状态，λ 为衰减，s 是上一时刻发放指示，x 是输入，E 是图边，Op 为图算子。

**成果与边界**　TactileSGNet 在事件物体识别上实现脉冲图网络。此任务的输出是物体类。

- **数据**　仓库实见 Ev-Objects.zip、Ev-Containers.zip，数据许可需核。
- **代码、模型与许可**　有训练和图转换代码，旧版 PyTorch 与 CUDA 依赖，未确认许可和现成权重。
- **复现范围 · 部分**　有可用的部分材料。完整实验仍缺适配、授权、日志或权重。

**本项目怎么用**　如要探索事件编码，与相同采样、相同输入的非脉冲模型比较，别直接输出反射动作。

[回到本组](#本组结论) · [总索引](README.md)

## G13

**robotology/peripersonal-space**

GitHub · 快照 d3cf9768 · 仓库快照 · [固定版本](https://github.com/robotology/peripersonal-space/tree/d3cf9768d29293c271441ba6e9a80e821f733bdc) · [当前仓库](https://github.com/robotology/peripersonal-space)

**问题与目标**　能否利用接近过程预测接触将发生在哪里？

**公式与方法 · 方法概括或项目改写**　README · 记录每个触觉单元视觉感受野中的正负事件。项目可估 p=n正/(n正+n负)，n正、n负 为触及、未触及次数，p 为局部接触频率，零样本留空。

**成果与边界**　在 iCub 上利用视觉接近与触觉确认建立近体空间表示。

- **数据**　学习记录依赖具体机体、观察视角和交互，完整训练日志未核。
- **代码、模型与许可**　GPL-2.0，依赖 iCub 感知链，可与 [G01](09-repos.md#g01) 联用。
- **复现范围 · 部分**　有可用的部分材料。完整实验仍缺适配、授权、日志或权重。

**本项目怎么用**　设置同样接近但未触及的对照，避免将预期或已开始转向归因于触觉。

[回到本组](#本组结论) · [总索引](README.md)
