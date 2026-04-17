# 9 策略学习高级技巧 视觉补强

- 来源章节：`book/chapters/09_advanced-policy-learning.md`
- 页图目录：`book/page-images/09_advanced-policy-learning`
- 说明：本文件为在失效 Python 环境下补建的等价视觉摘要，公式与图意以页图为准。

## Batch 1

## Page 147
### 公式与符号修复
- 置信域方法从一般优化问题开始：
  $$
  \max_{\theta} J(\theta).
  $$
- 所有数值优化都在迭代更新参数：
  $$
  \theta_{\text{new}} \leftarrow \mathrm{Update}(\mathrm{Data}; \theta_{\text{now}}).
  $$
- 一个典型的置信域写法是
  $$
  N(\theta_{\text{now}})
  =
  \left\{
    \theta \,\middle|\, \lVert \theta-\theta_{\text{now}} \rVert_2 \le \Delta
  \right\}.
  $$
- 置信域近似要求在邻域内
  $$
  L(\theta \mid \theta_{\text{now}})
  \approx
  J(\theta),
  \qquad
  \forall \theta \in N(\theta_{\text{now}}).
  $$

### 图表在讲什么
- 图 9.1 画的是一个以 $\theta_{\text{now}}$ 为球心、半径为 $\Delta$ 的圆球区域。
- 图意是：只在这个小邻域里，我们才敢相信近似函数 $L$ 真的像目标函数 $J$。

### 给总结 agent 的提醒
- 一定要先讲“TRPO 不是直接猛冲，而是先限制每次改动的步子”。
- 这里的核心直觉不是复杂公式，而是“只在小范围内相信近似”。

## Page 148
### 公式与符号修复
- 在置信域内寻找最大化近似函数的解：
  $$
  \theta_{\text{new}}
  =
  \arg\max_{\theta \in N(\theta_{\text{now}})}
  L(\theta \mid \theta_{\text{now}}).
  $$

### 图表在讲什么
- 图 9.2(a) 说明：$L(\theta \mid \theta_{\text{now}})$ 只是在 $\theta_{\text{now}}$ 附近模仿 $J(\theta)$。
- 图 9.2(b) 用虚线框出“近似可信”的小区域，这就是置信域。
- 图 9.2(c) 表示：新参数 $\theta_{\text{new}}$ 不是在全局乱搜，而是在可信区域里挑一个让 $L$ 最大的点。

### 给总结 agent 的提醒
- 很适合把 TRPO 解释成“两步法”：先做近似，再在小范围内优化近似。
- 可以顺手提醒：置信域方法是一个框架，不是单一固定算法。

## Page 149
### 公式与符号修复
- 状态价值函数和目标函数分别是
  $$
  V_{\pi}(s)
  =
  E_{A\sim\pi(\cdot \mid s;\theta)}
  \left[
    Q_{\pi}(s,A)
  \right]
  =
  \sum_{a\in\mathcal{A}} \pi(a \mid s;\theta)\,Q_{\pi}(s,a),
  $$
  $$
  J(\theta) = E_S\left[V_{\pi}(S)\right].
  $$
- 把状态价值改写成旧策略下的期望：
  $$
  V_{\pi}(s)
  =
  E_{A\sim\pi(\cdot \mid s;\theta_{\text{now}})}
  \left[
    \frac{\pi(A \mid s;\theta)}{\pi(A \mid s;\theta_{\text{now}})}
    \, Q_{\pi}(s,A)
  \right].
  $$
- 定理 9.1 的关键结论是
  $$
  J(\theta)
  =
  E_S
  \left[
    E_{A\sim\pi(\cdot \mid S;\theta_{\text{now}})}
    \left[
      \frac{\pi(A \mid S;\theta)}{\pi(A \mid S;\theta_{\text{now}})}
      \, Q_{\pi}(S,A)
    \right]
  \right].
  $$

### 图表在讲什么
- 这一页没有插图，重点是把“当前想优化的新策略”写成“旧策略采样下的带权期望”。

### 给总结 agent 的提醒
- 比例项 $\frac{\pi(A \mid S;\theta)}{\pi(A \mid S;\theta_{\text{now}})}$ 要讲成“重要性权重”，不要只把它当成符号。
- 这一页是 TRPO 推导真正起飞的地方，要说明为什么可以继续沿用旧策略收集的数据。

## Page 150
### 公式与符号修复
- 用旧策略生成一条轨迹：
  $$
  s_1,a_1,r_1,s_2,a_2,r_2,\ldots,s_n,a_n,r_n.
  $$
- 对目标函数的蒙特卡洛近似是
  $$
  L(\theta \mid \theta_{\text{now}})
  =
  \frac{1}{n}
  \sum_{t=1}^{n}
  \frac{\pi(a_t \mid s_t;\theta)}{\pi(a_t \mid s_t;\theta_{\text{now}})}
  \, Q_{\pi}(s_t,a_t).
  $$
- 再用旧策略下的折扣回报
  $$
  u_t
  =
  r_t + \gamma r_{t+1} + \gamma^2 r_{t+2} + \cdots + \gamma^{n-t} r_n
  $$
  近似动作价值，得到
  $$
  \widetilde L(\theta \mid \theta_{\text{now}})
  =
  \frac{1}{n}
  \sum_{t=1}^{n}
  \frac{\pi(a_t \mid s_t;\theta)}{\pi(a_t \mid s_t;\theta_{\text{now}})}
  \, u_t.
  $$
- 于是 TRPO 要解的约束优化问题写成
  $$
  \max_{\theta}\ \widetilde L(\theta \mid \theta_{\text{now}})
  \quad
  \text{s.t.}\quad
  \theta \in N(\theta_{\text{now}}),
  $$
  或者球形约束
  $$
  \max_{\theta}\ \widetilde L(\theta \mid \theta_{\text{now}})
  \quad
  \text{s.t.}\quad
  \lVert \theta-\theta_{\text{now}} \rVert_2 \le \Delta.
  $$

### 图表在讲什么
- 无独立插图，这页是“两个近似串起来”的关键页面。

### 给总结 agent 的提醒
- 一定要讲清第二次近似的前提：只有新旧策略足够接近时，旧回报 $u_t$ 才能近似新策略下的价值。
- 这也正是为什么 TRPO 必须限制更新步长。

## Batch 2

## Page 151
### 公式与符号修复
- 书里更推荐用 KL 散度定义置信域：
  $$
  \max_{\theta}\ \widetilde L(\theta \mid \theta_{\text{now}})
  \quad
  \text{s.t.}\quad
  \frac{1}{t}
  \sum_{i=1}^{t}
  \mathrm{KL}
  \left[
    \pi(\cdot \mid s_i;\theta_{\text{now}})
    \,\middle\|\,
    \pi(\cdot \mid s_i;\theta)
  \right]
  \le \Delta.
  $$

### 图表在讲什么
- 无独立插图，这页主要比较两种置信域：球形约束更直观，KL 约束更贴近“策略分布不要变太多”。

### 给总结 agent 的提醒
- 摘要里不必细讲约束优化的数值算法，但要说清楚：TRPO 难实现，难点就在第二步求解带约束最大化。
- 可以把 KL 约束翻译成“限制新旧策略分布不要一下子变形太大”。

## Page 152
### 公式与符号修复
- 超级玛丽示例里的动作概率是
  $$
  p_1 = \pi(\text{左} \mid s;\theta)=0.03,\qquad
  p_2 = \pi(\text{右} \mid s;\theta)=0.96,\qquad
  p_3 = \pi(\text{上} \mid s;\theta)=0.01.
  $$
- 离散分布的熵定义为
  $$
  \mathrm{Entropy}(p)
  =
  -\sum_{i=1}^{3} p_i \ln p_i.
  $$
- 对策略网络输出的熵，书里定义
  $$
  H(s;\theta)
  \triangleq
  \mathrm{Entropy}\!\left[\pi(\cdot \mid s;\theta)\right]
  =
  -\sum_{a\in\mathcal{A}} \pi(a \mid s;\theta)\,\ln \pi(a \mid s;\theta).
  $$

### 图表在讲什么
- 图 9.3 左图概率更平均，因此熵大；右图概率几乎都压在单一动作上，因此熵小。
- 图意是：熵越大，策略越愿意尝试不同动作；熵越小，策略越接近“只做一个动作”。

### 给总结 agent 的提醒
- 一定要点破熵正则背后的动机：不是为了数学好看，而是为了防止策略过早变得太确定、太保守。
- 这里很适合用“探索 vs. 稳妥”来解释。

## Page 153
### 公式与符号修复
- 带熵正则的目标写成
  $$
  \max_{\theta}\ J(\theta) + \lambda \cdot E_S\left[H(S;\theta)\right].
  $$
- 目标函数梯度记为
  $$
  g(\theta)
  \triangleq
  \nabla_{\theta}
  \left[
    J(\theta) + \lambda \cdot E_S\left[H(S;\theta)\right]
  \right].
  $$
- 单样本无偏估计应写作
  $$
  \widetilde g(s,a;\theta)
  \triangleq
  \left[
    Q_{\pi}(s,a) - \lambda \ln \pi(a \mid s;\theta) - \lambda
  \right]
  \cdot
  \nabla_{\theta}\ln \pi(a \mid s;\theta).
  $$
- 参数更新是
  $$
  \theta \leftarrow \theta + \beta \cdot \widetilde g(s,a;\theta).
  $$
- 熵梯度的中间结论是
  $$
  \frac{\partial H(s;\theta)}{\partial \theta}
  =
  -
  E_{A\sim\pi(\cdot \mid s;\theta)}
  \left[
    \left(\ln \pi(A \mid s;\theta) + 1\right)
    \frac{\partial \ln \pi(A \mid s;\theta)}{\partial \theta}
  \right].
  $$

### 图表在讲什么
- 无独立插图，这页重点是把“奖励最大化”和“熵最大化”合成一个新的策略梯度。

### 给总结 agent 的提醒
- 初学者容易只记住“加了个熵项”；要明确说出它等价于给探索额外发奖励。
- `-\lambda \ln \pi(a \mid s;\theta)` 这项直觉上是在惩罚过于自信的动作概率。

## Page 154
### 公式与符号修复
- 书里把原始策略梯度写成
  $$
  \frac{\partial J(\theta)}{\partial \theta}
  =
  E_S
  \left\{
    E_{A\sim\pi(\cdot \mid S;\theta)}
    \left[
      Q_{\pi}(S,A)
      \frac{\partial \ln \pi(A \mid S;\theta)}{\partial \theta}
    \right]
  \right\}.
  $$
- 再与熵梯度相加，得到
  $$
  \frac{\partial}{\partial \theta}
  \left[
    J(\theta) + \lambda \cdot E_S\left[H(S;\theta)\right]
  \right]
  =
  E_S
  \left\{
    E_{A\sim\pi(\cdot \mid S;\theta)}
    \left[
      \left(
        Q_{\pi}(S,A) - \lambda \ln \pi(A \mid S;\theta) - \lambda
      \right)
      \frac{\partial \ln \pi(A \mid S;\theta)}{\partial \theta}
    \right]
  \right\}.
  $$

### 图表在讲什么
- 无图，这页是在证明定理 9.2 的最后一步。

### 给总结 agent 的提醒
- 摘要里不用搬完整证明，但要说清：熵正则并没有换掉策略梯度框架，只是把梯度里的“评价分数”改了。

## Batch 3

## Page 155
### 公式与符号修复
- 知识点页的三条主线应保留：
  - 置信域方法是“先近似，再在可信范围内最大化”的优化框架。
  - TRPO 比普通策略梯度更稳定、样本利用率更高，但实现更难。
  - 熵正则鼓励策略分布更均匀，从而增强探索。

### 图表在讲什么
- 无图，这是全章收束页。

### 给总结 agent 的提醒
- 结尾最好把 TRPO 和熵正则放在同一张心智图里：一个控制“每次改多大”，一个控制“别太快只押一个动作”。

## Page 156
### 公式与符号修复
- 本页主要是相关文献，没有新增核心公式。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 可以在正文最后轻提：TRPO 是 2015 年的重要方法，熵正则后来也成为很多策略方法的标准配件。
