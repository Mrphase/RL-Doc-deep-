# 13 并行计算 视觉补强

- 来源章节：`book/chapters/13_parallel-computing.md`
- 页图目录：`book/page-images/13_parallel-computing`
- 说明：原始 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/13_parallel-computing.md` 调用因失效的 Store Python 绑定未能启动，本文件按页图手工补建；公式、图意与符号以页图为准。

## Batch 1

## Page 203
### 公式与符号修复
- 最小二乘回归目标写作
  $$
  \min_w \left\{ L(w) \triangleq \frac{1}{2n} \sum_{j=1}^{n} (x_j^T w - y_j)^2 \right\}.
  $$
- 梯度下降更新是
  $$
  w \leftarrow w - \eta \cdot \nabla_w L(w).
  $$
- 梯度可拆成样本梯度的平均：
  $$
  \nabla_w L(w) = \frac{1}{n} \sum_{j=1}^{n} g(x_j, y_j; w),
  \qquad
  g(x_j, y_j; w) \triangleq (x_j^T w - y_j)\, x_j \in \mathbb{R}^d.
  $$
- 两块处理器的例子里，总梯度被拆成两段局部和，页图把它们记成 $\tilde g^1$ 和 $\tilde g^2$，最后有
  $$
  \nabla_w L(w) = \frac{1}{n} (\tilde g^1 + \tilde g^2).
  $$

### 图表在讲什么
- 本页没有图，但公式下方的括号注释很关键：它在强调“总梯度可以拆成多块局部梯度，再汇总”。

### 给总结 agent 的提醒
- 开篇要先讲清并行计算想缩短的是钟表时间，不是把优化问题本身改了。
- 对初学者要把 $g(x_j, y_j; w)$ 解释成“单个样本贡献的一小块梯度”。

## Page 204
### 公式与符号修复
- 本页核心符号不是新公式，而是广播里的参数向量 $w \in \mathbb{R}^d$。
- `broadcast` 表示服务器把同一份参数发给全部 worker。
- `map` 表示全部 worker 并行执行同一个映射函数。

### 图表在讲什么
- 图 13.1 画的是广播：中央服务器把同一条消息发送给所有节点。
- 图 13.2 画的是映射：每个节点用自己的本地数据，执行同一个函数做本地计算。
- 书里强调 MapReduce 是 client-server 架构：服务器负责协调，worker 负责主要计算。

### 给总结 agent 的提醒
- 不要把 MapReduce 讲成“节点随便互相发消息”；这里是服务器和 worker 通信，worker 之间不互通。
- 广播和映射最好直接翻译成“同一份参数发出去”“同一个函数一起算”，读者更容易懂。

## Page 205
### 公式与符号修复
- 映射函数把三元组 $(x_j, y_j, w)$ 映射到向量
  $$
  z_j = (x_j^T w - y_j)\, x_j.
  $$
- `reduce` 常见的归约函数包括 `sum`、`mean`、`count`。
- 数据并发的集合划分写作：把样本编号集合 $\{1, 2, \ldots, n\}$ 划分成 $I_1, \ldots, I_m$。

### 图表在讲什么
- 图 13.3 是规约：多个 worker 先把本地结果聚合，再回传给服务器。
- 图 13.4 是数据并发：每个 worker 拿到一部分样本，而不是拿到一部分参数。

### 给总结 agent 的提醒
- 这页一定要把“数据并发”和“模型并发”区分开，本章只讨论前者。
- `z_j` 其实就是单样本梯度，后面规约时别把它说成原始数据。

## Page 206
### 公式与符号修复
- 并行梯度下降的映射函数写作
  $$
  g(x, y, w) = (x^T w - y)\, x.
  $$
- 第 $k$ 个 worker 对所有 $j \in I_k$ 做
  $$
  z_j = (x_j^T w_{\text{now}} - y_j)\, x_j.
  $$
- 当前参数处的全局梯度是
  $$
  \nabla_w L(w_{\text{now}}) = \frac{1}{n} \sum_{j=1}^{n} z_j.
  $$
- 本地先规约得到
  $$
  \tilde g^k \triangleq \sum_{j \in I_k} z_j,
  \qquad
  k = 1, \ldots, m.
  $$
- 服务器汇总后得到
  $$
  \nabla_w L(w_{\text{now}}) \leftarrow \frac{1}{n} \sum_{k=1}^{m} \tilde g^k.
  $$

### 图表在讲什么
- 图 13.5 是完整流水线：服务器先广播 $w_{\text{now}}$，各节点映射、局部规约，再由服务器汇总梯度并做梯度下降，得到 $w_{\text{new}}$。

### 给总结 agent 的提醒
- 这页最重要的直觉是“先本地求和再回传”，这样通信量从 $nd$ 级别降到 $md$ 级别。
- 讲图时要点名四步：广播、映射、规约、更新参数。

## Batch 2

## Page 207
### 公式与符号修复
- 服务器最终更新参数：
  $$
  w_{\text{new}} \leftarrow w_{\text{now}} - \eta \cdot \nabla_w L(w_{\text{now}}).
  $$
- 加速比定义为
  $$
  \text{加速比} = \frac{\text{使用一个节点所需的钟表时间}}{\text{使用 } m \text{ 个节点所需的钟表时间}}.
  $$

### 图表在讲什么
- 图 13.6 是加速比曲线：蓝线表示理想情况，加速比等于节点数 $m$；红线表示真实情况，通常低于理想线。

### 给总结 agent 的提醒
- 一定要把“钟表时间”和“处理器时间”分开解释，否则读者会误以为并行让总算力消耗也变少了。
- 可以把加速比说成“单机时间除以并行时间”。

## Page 208
### 公式与符号修复
- 通信时间的粗略估计是
  $$
  \text{通信时间} \approx \frac{\text{通信量}}{\text{带宽}} + \text{延迟}.
  $$
- 本章前面的并行梯度下降例子中，每轮通信量数量级是 $O(md)$。

### 图表在讲什么
- 本页无图，重点在于解释两个代价来源：
  - 通信量大，传输的数据多；
  - 延迟大，哪怕数据包很小，每次通信也有固定开销。

### 给总结 agent 的提醒
- 这是“为什么并行不能无限提速”的关键页，必须点出通信有时比计算还慢。
- 不要把延迟说成带宽问题；书里明确说它更接近“每次通信的固定起步价”。

## Page 209
### 公式与符号修复
- 本页核心不是公式，而是同步屏障和 `straggler effect`。
- `straggler` 也叫 `outlier`，意思是明显拖慢整体的掉队节点。

### 图表在讲什么
- 图 13.7 用时间轴画出同步算法：蓝色是计算、绿色是通信、黑色竖线是同步屏障。
- 重点是“所有节点都算完，系统才能统一往前走”，所以快节点会空等慢节点。

### 给总结 agent 的提醒
- “短板效应”要讲出来，这是同步算法的核心代价。
- 这一页最好用排队的比喻，帮助读者理解为什么同步会浪费算力。

## Page 210
### 公式与符号修复
- 第 $k$ 个 worker 的本地梯度写作
  $$
  \tilde g^k = \frac{1}{|I_k|} \sum_{j \in I_k} (x_j^T w_{\text{now}} - y_j)\, x_j.
  $$
- 页图中特别强调服务器可以单独和某个 worker 通信，不需要全体一起等。

### 图表在讲什么
- 图 13.8 画异步算法的时间轴：没有同步屏障，节点算完就通信，再立刻开始下一轮。
- 图 13.9 画异步梯度下降的结构：每个 worker 单独向服务器取参数、回传梯度。

### 给总结 agent 的提醒
- 讲异步时一定要说“worker 之间不通信，也不等待”。
- 这页还提到 MPI 和 Ray，可作为工程实现例子，但正文不用展开太多。

## Batch 3

## Page 211
### 公式与符号修复
- 服务器收到某个 worker 的梯度后，立即更新：
  $$
  w_{\text{new}} \leftarrow w_{\text{now}} - \eta \cdot \tilde g^k.
  $$
- 同步并行梯度下降的更新方式是
  $$
  w_{\text{new}} \leftarrow w_{\text{now}} - \eta \cdot \nabla_w L(w_{\text{now}}).
  $$

### 图表在讲什么
- 本页无图，重点在于对比：
  - 同步时，所有 worker 用的是同一个 $w_{\text{now}}$；
  - 异步时，不同 worker 可能拿到不同版本的参数。

### 给总结 agent 的提醒
- 这里必须讲清“异步更快，但梯度可能是旧参数算出来的”，这是算法本质差异。
- 书里的结论是：理论上异步需要更多计算量，但实际钟表时间常常更短。

## Page 212
### 公式与符号修复
- DQN 记作
  $$
  Q(s, a; w),
  $$
  目标网络记作
  $$
  Q(s, a; w^-).
  $$
- 异步并行双 Q 学习沿用“worker 算梯度、服务器改参数”的 parameter server 思路。

### 图表在讲什么
- 图 13.10 画的是异步 DQN 架构：每个 worker 都有自己的环境、经验回放数组和 DQN；服务器维护最新 DQN 参数。
- 页图中特别说明：目标网络没有画出来，但每个 worker 本地都有。

### 给总结 agent 的提醒
- 这页要点是“每个 worker 都像一台独立玩游戏的训练机”，不是共享一个环境。
- 说明双 Q 学习是异策略，所以经验回放在这里是合法的。

## Page 213
### 公式与符号修复
- $\epsilon$-greedy 策略写作
  $$
  a_t =
  \begin{cases}
  \arg\max_a Q(s_t, a; w_{\text{now}}), & \text{以概率 } (1 - \epsilon), \\
  \text{均匀抽取 } A \text{ 中的一个动作}, & \text{以概率 } \epsilon.
  \end{cases}
  $$
- 目标网络的软更新是
  $$
  w^-_{\text{new}} \leftarrow \tau \cdot w_{\text{new}} + (1 - \tau) \cdot w^-_{\text{now}}.
  $$
- 双 Q 学习的 TD 目标：
  $$
  \hat y_j = r_j + \gamma \cdot Q(s'_j, a'_j; w^-_{\text{new}}),
  \qquad
  a'_j = \arg\max_a Q(s'_j, a; w_{\text{new}}).
  $$
- 目标函数与梯度：
  $$
  L(w) \triangleq \frac{1}{2b} \sum_{j=1}^{b} \left[ Q(s_j, a_j; w) - \hat y_j \right]^2,
  \qquad
  \tilde g^k = \nabla_w L(w_{\text{new}}).
  $$
- 服务器更新：
  $$
  w_{\text{new}} \leftarrow w_{\text{now}} - \alpha \cdot \tilde g^k.
  $$

### 图表在讲什么
- 图 13.10 的箭头关系很关键：动作 $a$ 发给环境，环境回出状态 $s$、奖励 $r$，四元组进回放数组，再从回放数组抽样做训练。

### 给总结 agent 的提醒
- 讲这一页时要突出“收集经验”和“回放训练”是并行进行的。
- `w^-` 是目标网络参数，不要和服务器上的最新 `w` 混在一起。

## Page 214
### 公式与符号修复
- A3C 里的三个网络参数分别是：
  - 策略网络 $\pi(a \mid s; \theta)$；
  - 价值网络 $v(s; w)$；
  - 目标价值网络 $v(s; w^-)$。
- 目标网络更新：
  $$
  w^-_{\text{new}} \leftarrow \tau \cdot w_{\text{new}} + (1 - \tau) \cdot w^-_{\text{now}}.
  $$
- TD 目标和 TD 误差：
  $$
  \hat y_t = r_t + \gamma \cdot v(s_{t+1}; w^-_{\text{new}}),
  \qquad
  \delta_t = v(s_t; w_{\text{new}}) - \hat y_t.
  $$
- 累积梯度：
  $$
  \tilde g_w^k \leftarrow \tilde g_w^k + \delta_t \cdot \nabla_w v(s_t; w_{\text{new}}),
  $$
  $$
  \tilde g_\theta^k \leftarrow \tilde g_\theta^k + \delta_t \cdot \nabla_\theta \ln \pi(a_t \mid s_t; \theta_{\text{new}}).
  $$

### 图表在讲什么
- 图 13.11 画出 A3C 的 actor-critic 结构：环境给状态 $s$ 和奖励 $r$，策略网络输出动作 $a$，价值网络输出 TD 相关信号 $\delta$。

### 给总结 agent 的提醒
- A3C 是异步并行 A2C，关键区别不是换了思想，而是让多个 worker 同时跑各自环境。
- 书里把 $\delta_t$ 写成“估计值减目标值”；如果读者见过相反符号，要提醒这是记号约定问题。

## Batch 4

## Page 215
### 公式与符号修复
- 服务器端同时更新价值网络和策略网络：
  $$
  w_{\text{new}} \leftarrow w_{\text{now}} - \alpha \cdot \tilde g_w^k,
  $$
  $$
  \theta_{\text{new}} \leftarrow \theta_{\text{now}} - \beta \cdot \tilde g_\theta^k.
  $$

### 图表在讲什么
- 本页无图，是 A3C 服务器端更新的收束页。

### 给总结 agent 的提醒
- A3C 最后要让读者记住：worker 累积两种梯度，服务器分别更新两套参数。

## Page 216
### 公式与符号修复
- 本页没有新公式，是整章知识点总结。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 可以直接提炼成五句话：并行缩短钟表时间、加速比不理想、MapReduce 要同步、异步更高效、并行 RL 代表算法是异步双 Q 学习和 A3C。

## Page 217
### 公式与符号修复
- 习题 1 的加速比由题面可算出：
  $$
  \frac{100}{20} = 5.
  $$

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 正文通常不用讲习题，但如果想补一个直觉例子，可以借这个算例说明“8 个节点不一定带来 8 倍提速”。

## Page 218
### 公式与符号修复
- 本页主要是名词和文献：MapReduce、Hadoop、Spark、parameter server、Ray。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 可以顺手点出：2015 年那篇异步并行 RL 工作用了经验回放，2016 年的 A3C 论文不用经验回放。
