# 5 SARSA 算法 视觉补强

- 来源章节：`book/chapters/05_sarsa.md`
- 页图目录：`book/page-images/05_sarsa`

## Batch 1

## Page 75
### 公式与符号修复
- 本章目标要明确区分：
  $$
  \text{Q 学习学习的是 } Q_{\star}, \qquad \text{SARSA 学习的是 } Q_{\pi}.
  $$
- 图 5.1 是动作价值函数 $Q_{\pi}$ 的表格示意，3 行状态、4 列动作。
- 表格版 SARSA 的核心贝尔曼关系写作
  $$
  Q_{\pi}(s_t, a_t)
  =
  E_{S_{t+1}, A_{t+1}}
  \left[
    R_t + \gamma Q_{\pi}(S_{t+1}, A_{t+1})
    \mid S_t=s_t,\ A_t=a_t
  \right].
  $$
- 对右边做单步蒙特卡洛近似后得到
  $$
  r_t + \gamma Q_{\pi}(s_{t+1}, \tilde{a}_{t+1}),
  \qquad
  \tilde{a}_{t+1} \sim \pi(\cdot \mid s_{t+1}).
  $$

### 图表在讲什么
- 图 5.1 的重点不是数字大小，而是说明：如果状态空间和动作空间都有限，$Q_{\pi}(s,a)$ 可以直接存成一张表。

### 给总结 agent 的提醒
- 这页一定要讲清楚：SARSA 评估的是“当前策略 $\pi$ 下这个动作值多少”，不是“以后按最优走时值多少”。
- 书里提到 actor-critic 时，不要展开太多，只需说明 SARSA 常被拿来训练 critic。

## Page 76
### 公式与符号修复
- TD 目标应写作
  $$
  \hat{y}_t \triangleq r_t + \gamma q(s_{t+1}, \tilde{a}_{t+1}).
  $$
- 表格更新式应写作
  $$
  q(s_t, a_t) \leftarrow (1-\alpha) q(s_t, a_t) + \alpha \hat{y}_t.
  $$
- 若记
  $$
  \hat{q}_t = q(s_t, a_t), \qquad \hat{q}_{t+1} = q(s_{t+1}, \tilde{a}_{t+1}),
  $$
  则
  $$
  \hat{y}_t = r_t + \gamma \hat{q}_{t+1},
  \qquad
  \delta_t = \hat{q}_t - \hat{y}_t.
  $$
- 训练流程中的动作抽样都来自当前策略：
  $$
  a_t \sim \pi_{\text{now}}(\cdot \mid s_t),
  \qquad
  \tilde{a}_{t+1} \sim \pi_{\text{now}}(\cdot \mid s_{t+1}).
  $$

### 图表在讲什么
- 无独立插图，本页重点是把 SARSA 拆成具体的 8 步更新流程。

### 给总结 agent 的提醒
- 要解释 `SARSA` 这个名字来自五元组 `(s_t, a_t, r_t, s_{t+1}, \tilde{a}_{t+1})`。
- 这里的 $\tilde{a}_{t+1}$ 是“按当前策略抽出来、但未真正执行的下一动作”，这是初学者最容易漏掉的点。

## Page 77
### 公式与符号修复
- 图 5.2 的对比表应读成：
  $$
  \text{Q 学习：近似 } Q_{\star},\ \text{异策略},\ \text{可以使用经验回放};
  $$
  $$
  \text{SARSA：近似 } Q_{\pi},\ \text{同策略},\ \text{不能使用经验回放}.
  $$
- 旧经验的形式是
  $$
  (s_j, a_j, r_j, s_{j+1}),
  $$
  但这些经验对应的是旧行为策略 $\pi_{\text{old}}$，无法直接用来学习当前的 $Q_{\pi_{\text{now}}}$。

### 图表在讲什么
- 图 5.2 是全章最重要的概念图之一：它把“学谁”和“能不能经验回放”直接绑在一起。

### 给总结 agent 的提醒
- 需要明确说清原因，而不是只背定义：SARSA 不能经验回放，不是技术上做不到，而是因为旧数据不再对应当前策略下的 $Q_{\pi}$。

## Page 78
### 公式与符号修复
- 价值网络的理想目标写作
  $$
  q(s, a; w) = Q_{\pi}(s, a),
  \qquad
  \forall s \in \mathcal{S},\ a \in \mathcal{A}.
  $$
- 动作空间例子是
  $$
  \mathcal{A} = \{\text{左}, \text{右}, \text{上}\}.
  $$
- 价值网络输出示例写作
  $$
  q(s,\text{左};w)=219,\qquad
  q(s,\text{右};w)=-73,\qquad
  q(s,\text{上};w)=580.
  $$
- 神经网络版的 TD 目标、损失与梯度写作
  $$
  \hat{y}_t \triangleq r_t + \gamma q(s_{t+1}, \tilde{a}_{t+1}; w),
  $$
  $$
  L(w) \triangleq \frac{1}{2}\left[q(s_t, a_t; w)-\hat{y}_t\right]^2,
  $$
  $$
  \nabla_w L(w)=\bigl(\hat{q}_t-\hat{y}_t\bigr)\cdot \nabla_w q(s_t, a_t; w).
  $$

### 图表在讲什么
- 图 5.3 的重点是：输入是状态，输出是一整组动作价值；如果状态是图像可用卷积网络，如果状态是向量可用全连接网络。

### 给总结 agent 的提醒
- 不要把价值网络写成“输出动作概率”；它输出的是每个动作的价值分数。
- 这页和 DQN 的关联可以简要点出：网络形式很像，但 SARSA 学的是 $Q_{\pi}$ 而不是 $Q_{\star}$。

## Page 79
### 公式与符号修复
- 参数更新式写作
  $$
  w \leftarrow w - \alpha \cdot \delta_t \cdot \nabla_w q(s_t, a_t; w).
  $$
- 神经网络版训练流程中要保留
  $$
  \hat{q}_t = q(s_t, a_t; w_{\text{now}}),
  \qquad
  \hat{q}_{t+1} = q(s_{t+1}, \tilde{a}_{t+1}; w_{\text{now}}),
  $$
  $$
  \hat{y}_t = r_t + \gamma \hat{q}_{t+1},
  \qquad
  \delta_t = \hat{q}_t - \hat{y}_t.
  $$
- 最终更新写作
  $$
  w_{\text{new}}
  \leftarrow
  w_{\text{now}} - \alpha \cdot \delta_t \cdot \nabla_w q(s_t, a_t; w_{\text{now}}).
  $$

### 图表在讲什么
- 无独立插图，本页重点是把神经网络版 SARSA 也拆成可执行流程。

### 给总结 agent 的提醒
- 这里适合强调一句：表格版是“改一格数值”，网络版是“改整张网络参数”，但学习信号仍然是同一个 TD 误差。

## Batch 2

## Page 80
### 公式与符号修复
- 单步 TD 目标回顾为
  $$
  \hat{y}_t = r_t + \gamma q(s_{t+1}, a_{t+1}; w).
  $$
- 回报展开式写作
  $$
  U_t = R_t + \gamma R_{t+1} + \gamma^2 R_{t+2} + \cdots + \gamma^{n-t} R_n,
  $$
  $$
  U_{t+m} = R_{t+m} + \gamma R_{t+m+1} + \gamma^2 R_{t+m+2} + \cdots + \gamma^{n-t-m} R_n.
  $$
- 两者关系要写成
  $$
  U_t = \left(\sum_{i=0}^{m-1}\gamma^i R_{t+i}\right) + \gamma^m U_{t+m}.
  $$
- 定理 5.1 的结论是
  $$
  Q_{\pi}(s_t, a_t)
  =
  E
  \left[
    \left(\sum_{i=0}^{m-1}\gamma^i R_{t+i}\right)
    + \gamma^m Q_{\pi}(S_{t+m}, A_{t+m})
    \mid S_t=s_t,\ A_t=a_t
  \right].
  $$

### 图表在讲什么
- 本页没有插图，重点是把单步 TD 推广到多步 TD。

### 给总结 agent 的提醒
- 不必完整证明，但要让读者知道：多步 TD 不是拍脑袋拼出来的，而是从回报分解式推来的。

## Page 81
### 公式与符号修复
- 观测到的长度为 $m$ 的轨迹应写成
  $$
  r_t,\ s_{t+1}, a_{t+1}, r_{t+1},\ \ldots,\ s_{t+m}, a_{t+m}.
  $$
- $m$ 步 TD 目标写作
  $$
  \hat{y}_t
  \triangleq
  \left(\sum_{i=0}^{m-1}\gamma^i r_{t+i}\right)
  + \gamma^m q(s_{t+m}, a_{t+m}; w).
  $$
- 损失函数与更新式写作
  $$
  L(w) \triangleq \frac{1}{2}\left[q(s_t, a_t; w)-\hat{y}_t\right]^2,
  $$
  $$
  w \leftarrow w - \alpha \cdot (\hat{q}_t-\hat{y}_t)\cdot \nabla_w q(s_t, a_t; w).
  $$
- 整回合更新时，对所有 $t=1,\ldots,n-m$，
  $$
  \hat{y}_t = \sum_{i=0}^{m-1}\gamma^i r_{t+i} + \gamma^m \hat{q}_{t+m},
  \qquad
  \delta_t = \hat{q}_t - \hat{y}_t,
  $$
  $$
  w_{\text{new}}
  \leftarrow
  w_{\text{now}} - \alpha \sum_{t=1}^{n-m}\delta_t \cdot \nabla_w q(s_t, a_t; w_{\text{now}}).
  $$

### 图表在讲什么
- 无独立插图，本页是在把 $m$ 步 TD 目标真正落成训练算法。

### 给总结 agent 的提醒
- 要把多步 TD 说成“前面几步用真实奖励，最后一步再接一个估计”，这样读者更容易看出它处在蒙特卡洛和自举之间。

## Page 82
### 公式与符号修复
- 图 5.4 的三类目标关系应写成：
  $$
  \text{单步 TD 目标：}\quad \hat{y}_t = r_t + \gamma \hat{q}_{t+1},
  $$
  $$
  \text{$m$ 步 TD 目标：}\quad
  \hat{y}_t = \sum_{i=0}^{m-1}\gamma^i r_{t+i} + \gamma^m \hat{q}_{t+m},
  $$
  $$
  \text{观测到的回报：}\quad
  u_t = \sum_{i=0}^{n-t}\gamma^i r_{t+i}.
  $$
- 特例关系是：
  $$
  m=1 \Rightarrow \text{$m$ 步 TD 目标退化成单步 TD 目标},
  $$
  $$
  m=n-t+1 \Rightarrow \text{$m$ 步 TD 目标退化成观测回报 } u_t.
  $$
- 蒙特卡洛训练的损失与更新写作
  $$
  L(w) = \frac{1}{2}\left[q(s_t, a_t; w)-u_t\right]^2,
  \qquad
  w \leftarrow w - \alpha \nabla_w L(w).
  $$

### 图表在讲什么
- 图 5.4 不是新算法，而是在强调：回报和单步 TD 目标只是多步 TD 目标的两个端点。

### 给总结 agent 的提醒
- 这里要把“蒙特卡洛”和“TD”讲成一条连续谱，而不是完全无关的两类方法。
- 书里强调蒙特卡洛的优点是无偏，缺点是方差大。

## Page 83
### 公式与符号修复
- 单步 TD 目标仍然是
  $$
  \hat{y}_t = r_t + \gamma q(s_{t+1}, a_{t+1}; w).
  $$
- 自举的损失函数写作
  $$
  L(w)=\frac{1}{2}\left[q(s_t, a_t; w)-\hat{y}_t\right]^2.
  $$
- 偏差传播链条应写成
  $$
  q(s_{j+1}, a_{j+1}; w)\ \text{低估（或高估）}\ Q_{\pi}(s_{j+1}, a_{j+1})
  $$
  $$
  \Rightarrow\ \hat{y}_j\ \text{低估（或高估）}\ Q_{\pi}(s_j, a_j)
  $$
  $$
  \Rightarrow\ q(s_j, a_j; w)\ \text{低估（或高估）}\ Q_{\pi}(s_j, a_j).
  $$

### 图表在讲什么
- 图 5.5 用箱线图比较 $u_t$ 和 $\hat{y}_t$：
  - 蓝色的 $u_t$ 以 $Q_{\pi}(s_t,a_t)$ 为中心，但分布更宽，表示方差大；
  - 红色的 $\hat{y}_t$ 更集中，表示方差小，但中心偏离真实值，表示有偏。

### 给总结 agent 的提醒
- 这页要把“自举 = 用自己的估计更新自己”讲透，别只停在术语翻译。
- 脚注也很重要：单步 TD 目标里既有自举成分，也有蒙特卡洛成分。

## Page 84
### 公式与符号修复
- 本页只保留一个核心式子：
  $$
  \hat{y}_t
  =
  \left(\sum_{i=0}^{m-1}\gamma^i r_{t+i}\right)
  + \gamma^m q(s_{t+m}, a_{t+m}; w).
  $$

### 图表在讲什么
- 无图，本页是在做一句话收束：多步 TD 同时包含蒙特卡洛成分和自举成分，因此能在偏差与方差之间折中。

### 给总结 agent 的提醒
- 适合在总结里用“旋钮”类比：$m$ 越大，越像蒙特卡洛；$m$ 越小，越像自举。

## Batch 3

## Page 85
### 公式与符号修复
- 知识点页要保留三条：
  - SARSA 学的是 $Q_{\pi}$，Q 学习学的是 $Q_{\star}$。
  - SARSA 是同策略，不能使用经验回放。
  - 多步 TD 目标可以在蒙特卡洛与自举之间做平衡。

### 图表在讲什么
- 无图，是本章知识点的官方收束页。

### 给总结 agent 的提醒
- 正文结尾最好回到这三条主线，不要把重点散掉。

## Page 87
### 公式与符号修复
- 习题 1 的正确对象应是
  $$
  q(s, a; w)\ \text{近似的是 } Q_{\pi}.
  $$
- 习题 3 中再次出现的两个目标分别是
  $$
  \hat{y}_t = r_{t+1} + \gamma q(s_{t+1}, a_{t+1}; w),
  $$
  $$
  \hat{y}_t = \sum_{i=0}^{m-1}\gamma^i r_{t+i} + \gamma^m q(s_{t+m}, a_{t+m}; w).
  $$

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 习题反过来说明本章最该掌握的是：SARSA 近似谁、策略为什么会影响价值网络、以及多步 TD 为什么能减轻偏差。
