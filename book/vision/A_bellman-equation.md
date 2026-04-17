# A 贝尔曼方程 视觉补强

- 来源章节：`book/chapters/A_bellman-equation.md`
- 页图目录：`book/page-images/A_bellman-equation`
- 说明：原始 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/A_bellman-equation.md` 调用因失效的 Store Python 绑定未能启动，本文件按页图手工补建；公式、图意与符号以页图为准。

## Batch 1

## Page 311
### 公式与符号修复
- 定理 A.1 要写成
  $$
  Q_\pi(s_t, a_t)
  =
  \mathbb{E}_{S_{t+1}, A_{t+1}}
  \left[
  R_t + \gamma \cdot Q_\pi(S_{t+1}, A_{t+1})
  \mid S_t = s_t, A_t = a_t
  \right].
  $$
- 回报定义是
  $$
  U_t = \sum_{k=t}^{n} \gamma^{k-t} \cdot R_k,
  \qquad
  U_t = R_t + \gamma \cdot U_{t+1}.
  $$
- 证明里要保留两个记号：
  - $S_{t+1:} = \{S_{t+1}, S_{t+2}, \cdots\}$；
  - $A_{t+1:} = \{A_{t+1}, A_{t+2}, \cdots\}$。
- 关键中间式有三步：
  $$
  Q_\pi(s_t, a_t)
  =
  \mathbb{E}_{S_{t+1:}, A_{t+1:}}
  \left[
  R_t + \gamma \cdot U_{t+1}
  \mid S_t = s_t, A_t = a_t
  \right].
  $$
  $$
  \mathbb{E}_{S_{t+1:}, A_{t+1:}}
  \left[
  R_t
  \mid S_t = s_t, A_t = a_t
  \right]
  =
  \mathbb{E}_{S_{t+1}}
  \left[
  R_t
  \mid S_t = s_t, A_t = a_t
  \right].
  $$
  $$
  \mathbb{E}_{S_{t+1:}, A_{t+1:}}
  \left[
  U_{t+1}
  \mid S_t = s_t, A_t = a_t
  \right]
  =
  \mathbb{E}_{S_{t+1}, A_{t+1}}
  \left[
  Q_\pi(S_{t+1}, A_{t+1})
  \mid S_t = s_t, A_t = a_t
  \right].
  $$
- 定理 A.2 要写成
  $$
  Q_\pi(s_t, a_t)
  =
  \mathbb{E}_{S_{t+1}}
  \left[
  R_t + \gamma \cdot V_\pi(S_{t+1})
  \mid S_t = s_t, A_t = a_t
  \right].
  $$
- 定理 A.3 要写成
  $$
  V_\pi(s_t)
  =
  \mathbb{E}_{A_t, S_{t+1}}
  \left[
  R_t + \gamma \cdot V_\pi(S_{t+1})
  \mid S_t = s_t
  \right].
  $$

### 图表在讲什么
- 这一页没有图，核心是在同一页里连续给出三个“递推版”贝尔曼方程：$Q_\pi \to Q_\pi$、$Q_\pi \to V_\pi$、$V_\pi \to V_\pi$。
- 证明重点不是技巧花哨，而是把“未来总回报”拆成“眼前奖励 + 下一时刻之后的回报”，再用条件期望整理。

### 给总结 agent 的提醒
- 一定要把“为什么能递推”说成人话：因为长期回报本来就是由“这一跳”和“后面所有跳”拼起来的。
- 初学者最容易糊涂的是：为什么有时要对 $A_{t+1}$ 求期望，有时不要。讲清楚“如果下一步动作仍按策略随机采样，就要继续对动作求期望”。

## Page 312
### 公式与符号修复
- 页面开头先完成定理 A.3 的证明：
  $$
  V_\pi(S_t) = \mathbb{E}_{A_t}[Q(S_t, A_t)].
  $$
- 定理 A.4 的最优贝尔曼方程要写成
  $$
  Q_\star(s_t, a_t)
  =
  \mathbb{E}_{S_{t+1} \sim p(\cdot \mid s_t, a_t)}
  \left[
  R_t + \gamma \cdot \max_{A \in \mathcal{A}} Q_\star(S_{t+1}, A)
  \mid S_t = s_t, A_t = a_t
  \right].
  $$
- 证明中的最优动作价值函数定义是
  $$
  Q_\star(s, a) \triangleq \max_\pi Q_\pi(s, a),
  \qquad
  \forall s \in \mathcal{S},\ a \in \mathcal{A}.
  $$
- 关键逻辑要保留：
  - 先令最优策略函数 $\pi^\star = \arg\max_\pi Q_\pi(s, a)$；
  - 再用定理 A.1 得到 $Q_{\pi^\star}$ 的递推；
  - 最后利用 $A_{t+1} = \arg\max_A Q_\star(S_{t+1}, A)$ 是状态 $S_{t+1}$ 的确定性函数，把对 $A_{t+1}$ 的期望消掉。

### 图表在讲什么
- 这一页也没有图，重点是把“按当前策略继续走”替换成“下一步直接挑当前最优动作”。

### 给总结 agent 的提醒
- 这里一定要提醒读者：最优贝尔曼方程和策略贝尔曼方程的真正差别，不是符号从 $\pi$ 变成 $\star$，而是期望里的“下一步动作”变成了 `max`。
- 初学者常会把“先最大化再求期望”和“先求期望再最大化”混成一回事。这里书里的式子是对下一状态先取期望，同时在状态内对动作做最大化。

## Page 313-320
### 公式与符号修复
- 这些页是参考文献，没有新的定理、图表或需要补强的数学公式。

### 图表在讲什么
- 无。

### 给总结 agent 的提醒
- 总结正文无需展开参考文献。

## Page 321
### 公式与符号修复
- 这一页是致谢，没有新的数学内容。

### 图表在讲什么
- 无。

### 给总结 agent 的提醒
- 总结正文可忽略本页。
