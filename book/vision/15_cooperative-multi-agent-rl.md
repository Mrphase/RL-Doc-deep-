# 15 合作关系设定下的多智能体强化学习 视觉补强

- 来源章节：`book/chapters/15_cooperative-multi-agent-rl.md`
- 页图目录：`book/page-images/15_cooperative-multi-agent-rl`
- 说明：原始 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/15_cooperative-multi-agent-rl.md` 调用因失效的 Store Python 绑定未能启动，本文件按页图手工补建；公式、图意与符号以页图为准。

## Batch 1

## Page 231
### 公式与符号修复
- 全局状态由所有局部观测拼接而成：
  $$
  S = [O^1, O^2, \cdots, O^m].
  $$
- 图 15.1 明确区分了状态、观测、动作与目标函数。
- 只有在“完全合作”设定下，下面这些量才彼此相等：
  $$
  R^1 = \cdots = R^m = R,
  \quad
  U^1 = \cdots = U^m = U,
  $$
  $$
  Q_\pi^1 = \cdots = Q_\pi^m = Q_\pi,
  \quad
  V_\pi^1 = \cdots = V_\pi^m = V_\pi,
  \quad
  J^1 = \cdots = J^m = J.
  $$

### 图表在讲什么
- 图 15.1 是本章的总符号表。
- 观测是每个智能体各自拿到的局部信息，动作也是各自动作；但在完全合作时，奖励、回报、价值函数和目标函数可以统一成“团队的一份”。

### 给总结 agent 的提醒
- 一开头要提醒读者：本章和上一章的关键差别，不是“有很多人”，而是“每个人可能只看到局部”。
- 图 15.1 右侧“等式仅在完全合作下成立”必须点出来，否则读者容易误以为任何 MARL 都能共用一个目标。

## Page 232
### 公式与符号修复
- 完全合作关系的定义是所有智能体奖励相同：
  $$
  R^1 = R^2 = \cdots = R^m \triangleq R.
  $$
- 因而回报也相同：
  $$
  U^1 = U^2 = \cdots = U^m \triangleq U.
  $$
- 团队共同目标函数写作
  $$
  J(\theta^1, \cdots, \theta^m) = \mathbb{E}_S[V_\pi(S)].
  $$
- 策略学习的优化问题是
  $$
  \max_{\theta^1, \cdots, \theta^m} J(\theta^1, \cdots, \theta^m).
  $$
- 每个智能体分别做梯度上升：
  $$
  \theta^i \leftarrow \theta^i + \alpha_i \nabla_{\theta^i} J(\theta^1, \cdots, \theta^m).
  $$

### 图表在讲什么
- 本页没有插图，重点是把“多个人各学各的”改写成“大家都在优化同一个团队目标”。

### 给总结 agent 的提醒
- 要专门解释“目标相同不等于参数相同”；团队成员可以分工不同，所以 $\theta^i \neq \theta^j$ 很正常。
- 可以保留书里的“猪队友”直觉：别人策略变差，会直接拉低你的价值。

## Page 233
### 公式与符号修复
- 价值网络是共享的：
  $$
  v(s; w),
  \qquad
  s = [o^1, \cdots, o^m].
  $$
- 第 $i$ 个策略网络是
  $$
  \pi(a^i \mid s; \theta^i).
  $$
- 页图里的离散动作例子是
  $$
  \pi(\text{左} \mid s; \theta^i) = 0.2,
  \quad
  \pi(\text{右} \mid s; \theta^i) = 0.1,
  \quad
  \pi(\text{上} \mid s; \theta^i) = 0.7.
  $$

### 图表在讲什么
- 图 15.2 画的是共享价值网络：输入所有智能体观测，输出一个团队状态评分。
- 图 15.3 画的是单个智能体的策略网络：结构相同，但参数未必共享，输出该智能体动作分布。

### 给总结 agent 的提醒
- 这里要帮初学者建立一个很重要的角色分工：critic 看全局、actor 各管一个动作。
- 页图写得很清楚：即使每个智能体各自决策，原始 MAC-A2C 的输入仍然是全局观测，而不是本地观测。

## Page 234
### 公式与符号修复
- TD 目标是
  $$
  \hat y_t = r_t + \gamma \, v(s_{t+1}; w).
  $$
- 价值网络损失写作
  $$
  L(w) = \frac{1}{2}\left[v(s_t; w) - \hat y_t\right]^2.
  $$
- TD 误差定义为
  $$
  \delta_t = v(s_t; w) - \hat y_t.
  $$
- 价值网络更新是
  $$
  w \leftarrow w - \alpha \, \delta_t \, \nabla_w v(s_t; w).
  $$
- 合作关系 MARL 的策略梯度定理写作
  $$
  \nabla_{\theta^i} J(\theta^1, \cdots, \theta^m)
  =
  \mathbb{E}_{S, A}
  \left[
  \left(Q_\pi(S, A) - b\right)
  \nabla_{\theta^i}\ln \pi(A^i \mid S; \theta^i)
  \right].
  $$
- 联合动作分布是各策略的乘积：
  $$
  \pi(A \mid S; \theta^1, \cdots, \theta^m)
  \triangleq
  \pi(A^1 \mid S; \theta^1)\times \cdots \times \pi(A^m \mid S; \theta^m).
  $$

### 图表在讲什么
- 本页无图，重点是把单智能体 A2C 的 TD 训练和策略梯度搬到团队合作场景。
- 书中高亮框的核心信息是：合作关系下，每个智能体的梯度都可以看成“团队优势项乘上自己的 log 概率梯度”。

### 给总结 agent 的提醒
- 这页公式很多，总结时不要全抄；重点讲清“团队表现好坏由共享 critic 给分，但每个 actor 只对自己的动作概率负责”。
- 需要解释一下联合动作分布为什么是乘积：默认各智能体按各自策略独立采样。

## Batch 2

## Page 235
### 公式与符号修复
- 近似策略梯度更新可以写成
  $$
  \theta^i \leftarrow \theta^i + \beta \, \tilde g^i(s_t, a_t^i; \theta^i),
  $$
  也可以等价写成
  $$
  \theta^i
  \leftarrow
  \theta^i - \beta \, \delta_t \, \nabla_{\theta^i}\ln \pi(a_t^i \mid s_t; \theta^i).
  $$
- 实际实现里引入目标网络 $v(s; w^-)$。
- TD 目标与 TD 误差写作
  $$
  \hat y_t^- = r_t + \gamma \, \hat v_{t+1}^-,
  \qquad
  \delta_t = \hat v_t - \hat y_t^-.
  $$
- 目标网络软更新是
  $$
  w^-_{\text{new}} \leftarrow \tau w_{\text{new}} + (1-\tau) w^-_{\text{now}}.
  $$

### 图表在讲什么
- 本页没有图，内容是一套完整的 MAC-A2C 训练流程：采样联合动作、算 TD 误差、更新共享 critic，再更新每个 actor。

### 给总结 agent 的提醒
- 要提醒读者：这是 on-policy 方法，所以书上明确说不能用经验回放。
- 决策阶段虽然不再需要 critic，但原始 MAC-A2C 依然要求 actor 看到全局状态，这正是下一页“实现难点”的根源。

## Page 236
### 公式与符号修复
- 关键矛盾是第 $i$ 个智能体通常只能看到局部观测 $o^i$，而看不到
  $$
  s = [o^1, \cdots, o^m].
  $$
- 书上给出的两种应对方式是：
  $$
  \text{共享观测得到 } s,
  \quad \text{或近似成 } \pi(a^i \mid o^i; \theta^i),\ v(o^i; w^i).
  $$

### 图表在讲什么
- 本页无图，作用是解释为什么“公式看起来简单，工程上却不简单”。
- 训练价值网络、训练策略网络、执行策略三件事，原始形式都依赖全局状态，所以如果不通信就必须做近似。

### 给总结 agent 的提醒
- 这是本章的工程核心矛盾：通信更准但更慢，近似更快但信息不完整。
- 建议把它翻译成一句话：MARL 的很多架构，其实都在平衡“信息量”和“时延”。

## Page 237
### 公式与符号修复
- 图 15.4 对比三种架构时，三行公式分别是：
  $$
  v(s; w),\ \pi(a^i \mid s; \theta^i),
  $$
  $$
  v(o^i; w^i),\ \pi(a^i \mid o^i; \theta^i),
  $$
  $$
  v(s; w),\ \pi(a^i \mid o^i; \theta^i).
  $$

### 图表在讲什么
- 图 15.4 是本章最重要的对比图。
- 三种架构依次是：
  - 中心化训练 + 中心化决策
  - 去中心化训练 + 去中心化决策
  - 中心化训练 + 去中心化决策
- 图里还明确标出训练和决策各自是否需要通信。

### 给总结 agent 的提醒
- 可以直接给出结论：最实用的是 CTDE，也就是中心化训练、去中心化决策。
- 但不要一句话带过，要解释它为什么“训练时吃全局信息、部署时只吃本地观测”。

## Page 238
### 公式与符号修复
- 完全中心化时，中央控制器掌握联合动作
  $$
  a_t = [a_t^1, \cdots, a_t^m].
  $$
- 也掌握训练所需的四个量：
  $$
  s_t,\ s_{t+1},\ a_t,\ r_t.
  $$
- 完全合作时团队奖励可写成
  $$
  r_t^1 = r_t^2 = \cdots = r_t^m \triangleq r_t.
  $$
- 如果本地奖励需要汇总，则
  $$
  r_t = \tilde r_t^1 + \tilde r_t^2 + \cdots + \tilde r_t^m.
  $$

### 图表在讲什么
- 图 15.5 画的是中央控制器同时部署共享价值网络和全部策略网络。
- 智能体只负责上传观测、执行中央下发动作，本地不做决策。

### 给总结 agent 的提醒
- 这一页最该强调的不是“中心化更强”，而是“它忠实实现了原始 MAC-A2C，但通信链很长”。
- 机器人、无人车、无人机这些实时场景不适合完全中心化，这个例子很好用。

## Page 239
### 公式与符号修复
- 完全去中心化时，用局部观测近似原始模型：
  $$
  \pi(a^i \mid o^i; \theta^i),
  \qquad
  v(o^i; w^i).
  $$
- 各智能体参数互不共享：
  $$
  \theta^i \neq \theta^j,
  \qquad
  w^i \neq w^j.
  $$

### 图表在讲什么
- 图 15.6 说明每个智能体本地各有一个策略网络和一个价值网络，训练与决策都无需通信。
- 书上把这种方法也叫 `independent actor-critic`。

### 给总结 agent 的提醒
- 这里一定要指出：这是“把 MARL 当成很多个单智能体问题来做”的近似。
- 优点是快，缺点不是“略差一点”，而是可能根本学不好，因为别人的策略变化会让环境对你看起来不稳定。

## Page 240
### 公式与符号修复
- 每个本地智能体的 TD 目标与 TD 误差写作
  $$
  \hat y_t^i = r_t + \gamma \, \hat v_{t+1}^i,
  \qquad
  \delta_t^i = \hat v_t^i - \hat y_t^i.
  $$
- 本地 critic 更新是
  $$
  w_{\text{new}}^i
  \leftarrow
  w_{\text{now}}^i - \alpha \, \delta_t^i \, \nabla_{w^i} v(o_t^i; w_{\text{now}}^i).
  $$
- 本地 actor 更新是
  $$
  \theta_{\text{new}}^i
  \leftarrow
  \theta_{\text{now}}^i - \beta \, \delta_t^i \, \nabla_{\theta^i}\ln \pi(a_t^i \mid o_t^i; \theta_{\text{now}}^i).
  $$
- 中心化训练 + 去中心化决策时，动作采样公式变为
  $$
  a_t^i \sim \pi(\cdot \mid o_t^i; \theta_{\text{now}}^i).
  $$

### 图表在讲什么
- 本页前半部分收束去中心化方法，后半部分开始切入更流行的 CTDE。
- 书上特别加了“注”：去中心化训练本质上是 SARL，不是真正的 MARL。

### 给总结 agent 的提醒
- 这一页要把“independent actor-critic 为什么常常效果一般”讲清楚，因为它忽略了智能体之间的相互影响。
- 过渡到 CTDE 时，可以先说：既然训练时能接受通信，那就把全局信息留给 critic，用来稳定学习。

## Batch 3

## Page 241
### 公式与符号修复
- 图 15.7 中，中央控制器部署的是
  $$
  v(s; w),
  $$
  而每个智能体本地部署的是
  $$
  \pi(a^i \mid o^i; \theta^i).
  $$
- 训练时智能体上传的是局部观测 $o^i$，控制器回传的是 TD 误差 $\delta$。

### 图表在讲什么
- 图 15.7 只描述“中心化训练”：控制器看全局，策略网络仍放在各个智能体上。
- 图 15.8 描述“去中心化决策”：训练完成后控制器下线，智能体只依赖本地策略网络行动。

### 给总结 agent 的提醒
- 这两张图很适合用一句通俗话概括：训练时教练在场，部署时球员自己踢。
- 需要点出 CTDE 的关键不是“有没有中心”，而是“中心只在训练阶段存在”。

## Page 242
### 公式与符号修复
- 中央控制器把局部观测拼成全局状态：
  $$
  s_t = [o_t^1, \cdots, o_t^m],
  \qquad
  s_{t+1} = [o_{t+1}^1, \cdots, o_{t+1}^m].
  $$
- CTDE 训练时的 TD 目标与误差是
  $$
  \hat y_t^- = r_t + \gamma \, \hat v_{t+1}^-,
  \qquad
  \delta_t = \hat v_t - \hat y_t^-.
  $$
- critic 更新仍然是
  $$
  w_{\text{new}}
  \leftarrow
  w_{\text{now}} - \alpha \, \delta_t \, \nabla_w v(s_t; w_{\text{now}}).
  $$
- 每个 actor 的更新是
  $$
  \theta_{\text{new}}^i
  \leftarrow
  \theta_{\text{now}}^i
  - \beta \, \delta_t \, \nabla_{\theta^i}\ln \pi(a_t^i \mid o_t^i; \theta_{\text{now}}^i).
  $$

### 图表在讲什么
- 本页无新图，但把 CTDE 的训练步骤补全了。
- 共享的团队 TD 误差由中央控制器算出来，再广播给各智能体更新各自策略。

### 给总结 agent 的提醒
- 要明确说出：这套算法已经不等价于 15.2 节原始 MAC-A2C，因为策略输入从全局状态换成了局部观测。
- 但它保留了“critic 看全局”的优势，所以通常比完全去中心化更稳。

## Page 243
### 公式与符号修复
- 本页是知识点总结，无新公式。

### 图表在讲什么
- 核心结论有三句：
  - 完全合作时，所有智能体共享奖励、回报与价值函数；
  - 中心化更准但更慢，去中心化更快但更粗糙；
  - 最流行的是中心化训练 + 去中心化决策。

### 给总结 agent 的提醒
- 写总结收尾时，可以基本沿着这三句压缩。

## Page 244
### 公式与符号修复
- 习题给出的联合动作分布是
  $$
  \pi(A \mid S; \theta^1, \cdots, \theta^m)
  \triangleq
  \pi(A^1 \mid S; \theta^1)\times \cdots \times \pi(A^m \mid S; \theta^m).
  $$
- 题目要求证明
  $$
  \nabla_{\theta^i} J(\theta^1, \cdots, \theta^m)
  =
  \mathbb{E}_{S, A}
  \left[
  \left(Q_\pi(S, A) - V_\pi(S)\right)
  \nabla_{\theta^i}\ln \pi(A^i \mid S; \theta^i)
  \right].
  $$

### 图表在讲什么
- 本页没有图，作用是让读者亲手验证“带基线的多智能体策略梯度”。

### 给总结 agent 的提醒
- 正文里不必展开证明，但可以顺口提一句：基线本质上还是为了降方差。

## Page 245
### 公式与符号修复
- MAC-A2C 使用的基线是状态价值
  $$
  V_\pi(s) \triangleq \mathbb{E}_A[Q_\pi(s, A)].
  $$
- COMA 使用的反事实基线是
  $$
  Q_\pi^{-i}(s, a^{-i})
  \triangleq
  \mathbb{E}_{A^i}[Q_\pi(s, A^i, a^{-i})].
  $$
- 其中
  $$
  a^{-i} = [a^1, \cdots, a^{i-1}, a^{i+1}, \cdots, a^m].
  $$

### 图表在讲什么
- 本页无图，主要是文献脉络：完全去中心化很早就有，CTDE 近年来更流行，COMA 是更强但更复杂的代表方法。

### 给总结 agent 的提醒
- 如果想给读者一个“往后学什么”的方向，可以在末尾简短提一下 COMA：它把“其他人动作固定，只看我换动作会怎样”的反事实思想引入基线。
- 不建议把文献综述写太长，本章主线仍然是三种架构。

## Page 246
### 公式与符号修复
- 本页为空白收尾页，无需补充。

### 图表在讲什么
- 无。

### 给总结 agent 的提醒
- 无。
