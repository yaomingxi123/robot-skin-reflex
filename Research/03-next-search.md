# 下一轮精读提纲

[项目入口](../README.md) · [文献索引](../References/reading-list.md) · [资料入口](../References/resources.md)

## 首轮检索覆盖

截至 2026-12-23，本轮使用中英文网页和论文检索，交叉查看出版页、PubMed、arXiv、作者项目、CVF 论文、国内期刊、高校与机构资料、企业官网和 GitHub。优先收录对“受触后怎样动”给出直接证据、提供有力反例或能解释关键方法转折的来源。检索涵盖历史专著到当年前沿，未做封闭数据库的穷尽检索、系统综述或正式查新。

下一轮先问 **已有工作在怎样的实验条件下，已经回答了我们想问的问题**。直接相关性优先于刊名和仓库热度。检索中给传统控制、反例和无电子皮肤的路线保留位置。

## 当前精读顺序 · 2026-12-24

对照[共读路线](06-reading-guide.md)按组读。先核实直接证据，再判断方法能否迁移。

| 组别 | 查全文时优先找到 | 怎样影响课题 |
| --- | --- | --- |
| R44、R45 | 施触者是谁，有无声音、视线、接近提示，受触者在做什么 | 定义可见的定向、暂停与并行动作 |
| R41–R43、R51 | 观察者看见多少触前过程，量表问的是自然度、偏好还是拟人感 | 设计同动作换情境的评估 |
| R02、R03、R25、R49、R50 | 输入是否来自真实接触，评价预设动作还是未见过的受触者行为 | 划清执行、生成和行为迁移的贡献 |
| R46–R48、R56 | 参与者是否被明确要求停下或启动，阶段是如何定义的 | 避免把指令任务和自发反应混为一谈 |
| R53、R58、R61、R64、R68 | 输入力、握力、肌电、神经参数哪些为实测，哪些为模型输出 | 决定是否有证据进入第二模块 |
| 备查 R01、R05、R18、R22 | 只有定位、感知或回撤性能成为瓶颈时再深入 | 沿用已有皮肤，优先排查输入与执行问题 |

每篇按同一格式摘录。**问题 → 前人做法及局限 → 本文改变的变量 → 保持一致的条件 → 实际观测 → 原文表图或页码 → 反例与适用边界 → 本项目需要改变的决定**。第三方报道仅用于定位原始来源。未读全文的项标明“摘要线索”。

## 可复用检索组合

以下是可继续检索的词组。每行先分开检索，再按需要增加 robot、humanoid、pHRI 或对应中文词，避免长串关键词把小领域的文章排掉。

| 方向 | 英文关键词 | 中文关键词 |
| --- | --- | --- |
| 受触者的动作与偏好 | touch-evoked response, touch-responsive humanoid, human-initiated touch, reaction appropriateness | 受触反应、社会触觉、引起注意、触碰回应、拟人评价 |
| 真人受触 | recipient gaze, touch summons, tactile engagement, shoulder tap, task interruption, resumption lag | 受触者转向、触觉唤起注意、任务中断与恢复 |
| 反应生成与评价 | online action-reaction synthesis, human-likeness, matched mismatched gestures, human motion reference | 在线反应生成、情境错配、行为拟人性、跨人验证 |
| 调力与模型 | grip-load coupling, feedback gain modulation, shoulder hand coordination, spinal pathways, preflex | 握力负载耦合、反馈增益、肩手协同、脊髓反馈、肌肉黏弹性 |
| 接触与干扰控制 | robot skin, tactile withdrawal reflex, physical human–robot interaction, contact-aware tracking | 机械臂退让、物理人机交互、全身接触、外扰跟踪 |
| 竞争性方案 | intrinsic tactile sensing, proprioceptive contact estimation, vision-only, threshold baseline | 关节力矩接触估计、无皮肤触觉、固定动作偏好 |
| 配对数据 | human reaction motion, dyadic interaction, force motion synchronization, real versus inferred contact | 双人动捕、被动反应、接触推断、动作力同步 |
| 第二模块 | cutaneous withdrawal, task-dependent feedback, optimal feedback control, neuromorphic sensorimotor loop | 皮肤退缩反射、任务相关反馈、感觉运动回路、神经形态皮肤 |

若要比较“触觉是否必要”，检索时还应去掉 skin 一词，主动找关节力矩、接近觉或运动学估计的替代解释。查到相近论文后，沿参考文献回溯最早解决该问题的方法，再沿引用和作者项目追踪后续版本。以 DOI、题名和作者判重，同一工作只保留一个主记录。

## 大纲期的协作方式

本轮按单人分批推进，先拓宽检索，再收敛问题。正式申报前建议安排一次独立复核，集中检查创新声明、关键数字和数据对结论的支持程度。等设备和研究问题稳定，再写函数接口、训练任务与验收门槛。

### 给下一轮执行者的提示词

> 从 05、06 和 R44、R42、R02、R03、R49、R51 开始。检索是否已有研究将同一触碰在不同任务阶段下的真人反应分布迁移至机器人，并与相同动作库和执行条件下的无情境方案、人工规则比较。记录触前提示、无触碰对照、观察窗、任务阶段定义和跨人划分，区分行为、感知与执行。对第二模块另列 R53、R58、R61、R64、R68，标记输入输出、模型与独立测量。提供原文表图定位和反例，按证据缩小或放弃创新表述。未核全文处保留不确定性。
