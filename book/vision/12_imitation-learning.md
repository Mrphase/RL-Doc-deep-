# 12 模仿学习 视觉补强

- 来源章节：`book/chapters/12_imitation-learning.md`
- 页图目录：`book/page-images/12_imitation-learning`
- 说明：原始 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/12_imitation-learning.md` 调用因失效的 Store Python 绑定未能启动，本文件按页图手工补建；公式、图意与符号以页图为准。

## Batch 1

## Page 185
### 公式与符号修复
- 模仿学习和强化学习的共同点：都想学出一个策略。
- 核心差别：模仿学习向专家动作学，强化学习向环境奖励学。
- 行为克隆使用的数据集写作
  $$
  X = \{(s_1, a_1), \ldots, (s_n, a_n)\}.
  $$
- 连续控制里学的是确定性策略网络
  $$
  \mu(s; \theta).
  $$

### 图表在讲什么
- 图 12.1 是确定性策略网络结构：状态 $s$ 先经卷积网络提特征，再经全连接网络输出动作向量 $a$。
- 图意重点不是网络细节，而是“行为克隆在连续动作空间里等价于回归”。

### 给总结 agent 的提醒
- 开头一定要先把“目标相同、学习信号不同”讲清楚，否则读者容易把模仿学习误当成强化学习分支。
- 行为克隆最适合先讲成“把策略学习改写成监督学习”。

## Page 186
### 公式与符号修复
- 连续控制时，行为克隆的损失函数是
  $$
  L(s, a; \theta) \triangleq \frac{1}{2}\lVert \mu(s; \theta) - a \rVert^2.
  $$
- 参数更新写成
  $$
  \theta \leftarrow \theta - \beta \cdot \nabla_\theta L(s, a; \theta).
  $$
- 训练流程里的单步更新是
  $$
  \theta_{\text{new}} \leftarrow \theta_{\text{now}} - \beta \cdot \nabla_\theta L(s_j, a_j; \theta_{\text{now}}).
  $$
- 离散控制时，策略网络输出
  $$
  f = \pi(\cdot \mid s; \theta),
  $$
  例如可以是 $[0.2, 0.1, 0.7]^T$。

### 图表在讲什么
- 图 12.2 是离散动作空间里的策略网络：卷积网络提特征，全连接网络后接 softmax，输出每个动作的概率。
- 图意核心是：离散行为克隆更像多分类，不再是回归。

### 给总结 agent 的提醒
- 这一页很适合把“连续动作 = 回归，离散动作 = 分类”作为读者最先记住的对照。

## Page 187
### 公式与符号修复
- 动作的 one-hot 编码例子：
  $$
  a = \text{左} \Rightarrow \bar a = [1, 0, 0]^T,
  \qquad
  a = \text{右} \Rightarrow \bar a = [0, 1, 0]^T,
  \qquad
  a = \text{上} \Rightarrow \bar a = [0, 0, 1]^T.
  $$
- 交叉熵定义为
  $$
  H(\bar a, f) \triangleq - \sum_{i=1}^{|A|} \bar a_i \ln f_i.
  $$
- 离散控制的训练目标可以写成
  $$
  H\!\left[\bar a,\ \pi(\cdot \mid s; \theta)\right].
  $$
- 参数更新是
  $$
  \theta \leftarrow \theta - \beta \cdot \nabla_\theta H\!\left[\bar a,\ \pi(\cdot \mid s; \theta)\right].
  $$

### 图表在讲什么
- 本页无图，重点是把离散行为克隆彻底落成“分类器训练”。

### 给总结 agent 的提醒
- 解释 one-hot 时要强调：这里的人类动作本身就是监督学习里的标签。

## Batch 2

## Page 188
### 公式与符号修复
- 本页没有新增核心公式，重点是“错误累加”现象。

### 图表在讲什么
- 图 12.3 画的是行为克隆的恶性循环：从正常状态出发，一次不太好的动作会把智能体带到罕见状态，再导致更差动作，最后可能撞毁。
- 页图里状态链条是 $s_0 \to s_1 \to s_2 \to s_3$，其中越往后越偏离专家数据分布。

### 给总结 agent 的提醒
- 这张图非常关键，最好用“训练时只见过专家走法，部署后一旦走偏就没人教”来解释错误累加。
- 也要顺手讲清行为克隆的优势：可离线训练、成本低、适合做强化学习初始化。

## Page 189
### 公式与符号修复
- IRL 假设专家策略满足
  $$
  \pi^\star
  =
  \arg\max_\pi
  \mathbb{E}_{S_t, A_t, \ldots, S_n, A_n}
  \left[
  \sum_{k=t}^{n} \gamma^{k-t} \cdot R^\star(S_k, A_k)
  \right].
  $$
- 学习到的奖励网络写作
  $$
  R(s, a; \rho),
  $$
  用它去近似隐藏的真实奖励 $R^\star(s, a)$。

### 图表在讲什么
- 图 12.4 画的是“学徒学习”链条：先从专家黑箱策略反推出奖励，再用这个奖励做强化学习，最后得到策略网络。

### 给总结 agent 的提醒
- IRL 的关键不是“直接模仿动作”，而是“先猜专家到底在优化什么目标”。
- 可以提醒读者：本章只讲思路，不展开 IRL 的数学细节。

## Page 190
### 公式与符号修复
- 走格子例子里，可推断出的奖励结构包括：
  - 到绿色格子有正奖励 $r_+$；
  - 到红色格子有负奖励 $-r_-$；
  - 到终点有正奖励 $r_\star$；
  - 每走一步有小的负奖励 $-r_{\rightarrow}$。
- 奖励并不唯一；把所有奖励同时乘一个正常数，最优策略可以不变。
- 用学到的奖励训练策略时，先计算
  $$
  \hat r_t = R(s_t, a_t; \rho),
  \qquad
  \hat u_t \triangleq \sum_{k=t}^{n} \gamma^{k-t} \hat r_k.
  $$
- 例如用 REINFORCE 更新策略：
  $$
  \theta_{\text{new}}
  \leftarrow
  \theta_{\text{now}}
  +
  \beta \cdot
  \sum_{t=1}^{n}
  \gamma^{t-1} \cdot \hat u_t \cdot
  \nabla_\theta \ln \pi(a_t \mid s_t; \theta_{\text{now}}).
  $$

### 图表在讲什么
- 图 12.5 是两个走格子状态，蓝色箭头表示专家轨迹；读者要从轨迹反推出“绿色值得去、红色尽量躲、终点有吸引力、步数也有成本”。

### 给总结 agent 的提醒
- 一定要提醒读者：IRL 能从行为里推断奖励结构，但一般推不出唯一数值。

## Page 191
### 公式与符号修复
- 本页只补充了上页符号：
  $$
  \hat u_t \triangleq \sum_{k=t}^{n} \gamma^{k-t} \hat r_k.
  $$

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 如果正文不想堆细节，可以把 $\hat u_t$ 直接解释成“由学到的奖励函数算出的近似回报”。

## Batch 3

## Page 192
### 公式与符号修复
- GAIL 的目标是学出一个策略网络，让判别器分不清“这条轨迹来自专家还是来自当前策略”。
- GAN 的生成器写作
  $$
  x = G(s; \theta),
  $$
  其中输入 $s$ 来自均匀分布 $U(-1, 1)$ 或标准正态分布 $\mathcal{N}(0, 1)$。
- 判别器写作
  $$
  \hat p = D(x; \phi),
  $$
  输出是介于 $0$ 和 $1$ 之间的真假概率。

### 图表在讲什么
- 图 12.6、图 12.7 分别画出 GAN 的生成器和判别器。
- 图 12.8 画出训练生成器时的链路：固定判别器参数 $\phi$，只更新生成器参数 $\theta$。

### 给总结 agent 的提醒
- 讲 GAIL 前，先用 GAN 的“造假者 vs 鉴假者”比喻建立直觉，会轻松很多。

## Page 193
### 公式与符号修复
- 训练生成器时的损失函数是
  $$
  E(s; \theta)
  =
  \ln \left[1 - D(x; \phi)\right],
  \qquad
  \text{s.t. } x = G(s; \theta).
  $$
- 生成器更新式为
  $$
  \theta \leftarrow \theta - \beta \cdot \nabla_\theta E(s; \theta).
  $$
- 训练判别器时的损失函数是
  $$
  F(x^{\text{real}}, x^{\text{fake}}; \phi)
  =
  \ln \left[1 - D(x^{\text{real}}; \phi)\right]
  +
  \ln D(x^{\text{fake}}; \phi).
  $$
- 判别器更新式为
  $$
  \phi \leftarrow \phi - \eta \cdot \nabla_\phi F(x^{\text{real}}, x^{\text{fake}}; \phi).
  $$

### 图表在讲什么
- 图 12.9 画的是训练判别器时的路径：一边输入真实样本，一边输入生成样本，更新判别器参数 $\phi$。

### 给总结 agent 的提醒
- 这里要点明：GAN 是交替训练两个网络，不是单边优化。

## Page 194
### 公式与符号修复
- mini-batch 版本里，生成器平均梯度写成
  $$
  g_\theta = \frac{1}{b} \sum_{j=1}^{b} \nabla_\theta E(s_j; \theta_{\text{now}}).
  $$
- 判别器平均梯度写成
  $$
  g_\phi = \frac{1}{b} \sum_{j=1}^{b} \nabla_\phi F(x_j^{\text{real}}, x_j^{\text{fake}}; \phi_{\text{now}}).
  $$

### 图表在讲什么
- 本页无新图，重点是讲 GAN 的交替训练流程和“生成器、判别器不能失衡太多”。

### 给总结 agent 的提醒
- 如果正文想压缩 GAN 部分，只保留两个点：交替更新、判别器不能强到让生成器学不到信号。

## Batch 4

## Page 195
### 公式与符号修复
- GAIL 的训练数据是一批专家轨迹：
  $$
  \tau = [s_1, a_1, s_2, a_2, \ldots, s_m, a_m],
  $$
  $$
  X = \{\tau^{(1)}, \tau^{(2)}, \ldots, \tau^{(k)}\}.
  $$
- GAIL 的生成器就是策略网络
  $$
  \pi(a \mid s; \theta),
  \qquad
  f = \pi(\cdot \mid s; \theta).
  $$
- 由策略与环境交互得到轨迹
  $$
  \tau = [s_1, a_1, s_2, a_2, \ldots, s_n, a_n],
  $$
  其中
  $$
  a_t \sim \pi(\cdot \mid s_t; \theta),
  \qquad
  s_{t+1} \sim p(\cdot \mid s_t, a_t).
  $$
- 判别器写作
  $$
  \hat p = D(s, \cdot \mid \phi),
  $$
  其中某个动作对应的元素记为
  $$
  \hat p_a = D(s, a; \phi) \in (0, 1).
  $$

### 图表在讲什么
- 图 12.10 表示 GAIL 的生成器就是一个普通策略网络。
- 图 12.11 表示 GAIL 的判别器输入状态 $s$，输出每个动作为“专家动作”的概率。

### 给总结 agent 的提醒
- 这页必须讲清“GAIL 里的生成器不是生成图片，而是生成动作轨迹”。

## Page 196
### 公式与符号修复
- 判别器给出的每步“真实性回报”定义为
  $$
  u_t = \ln D(s_t, a_t; \phi).
  $$
- 用 TRPO 更新生成器时，目标函数是
  $$
  \tilde L(\theta \mid \theta_{\text{now}})
  \triangleq
  \frac{1}{n}
  \sum_{t=1}^{n}
  \frac{\pi(a_t \mid s_t; \theta)}{\pi(a_t \mid s_t; \theta_{\text{now}})}
  \cdot u_t.
  $$
- 带约束的更新问题是
  $$
  \theta_{\text{new}}
  =
  \arg\max_\theta \tilde L(\theta \mid \theta_{\text{now}});
  \qquad
  \text{s.t. } \operatorname{dist}(\theta_{\text{now}}, \theta) \le \Delta.
  $$
- 判别器损失写成
  $$
  F(\tau^{\text{real}}, \tau^{\text{fake}}; \phi)
  =
  \frac{1}{m}
  \sum_{t=1}^{m}
  \ln \left[1 - D(s_t^{\text{real}}, a_t^{\text{real}}; \phi)\right]
  +
  \frac{1}{n}
  \sum_{t=1}^{n}
  \ln D(s_t^{\text{fake}}, a_t^{\text{fake}}; \phi).
  $$
- 判别器参数更新式为
  $$
  \phi \leftarrow \phi - \eta \cdot \nabla_\phi F(\tau^{\text{real}}, \tau^{\text{fake}}; \phi).
  $$

### 图表在讲什么
- 本页无新图，重点是 GAIL 的两步交替优化：策略拿判别器打分当回报，判别器继续学习区分真假轨迹。

### 给总结 agent 的提醒
- 这里最值得强调的直觉是：GAIL 没有真实奖励，但把“看起来像不像专家”变成了替代奖励。

## Page 197
### 公式与符号修复
- 训练流程的第 3 步再次明确：
  $$
  u_t = \ln D(s_t^{\text{fake}}, a_t^{\text{fake}}; \phi_{\text{now}}),
  \qquad
  \forall t = 1, \ldots, n.
  $$

### 图表在讲什么
- 无图，本页是 GAIL 训练流程收束页。

### 给总结 agent 的提醒
- 正文可以把 GAIL 的单轮训练压成五步：抽专家轨迹、跑当前策略、判别器打分、更新策略、更新判别器。

## Batch 5

## Page 198
### 公式与符号修复
- 知识点页主线：
  - 模仿学习和强化学习作用相近，但学习信号不同。
  - 行为克隆本质是监督学习，优点是离线、低成本，缺点是错误累加。
  - IRL 是从专家策略反推奖励。
  - GAIL 是让策略生成的轨迹骗过判别器。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 收尾最好做一次三方法对比，帮助读者建立全章结构。

## Page 199
### 公式与符号修复
- 本页主要是相关文献，无新增核心公式。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 正文不用展开文献，只要点出 GAIL 是 2016 年提出的方法即可。

## Page 200
### 公式与符号修复
- 本页为空白过渡页，无章节内容。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 可忽略。

## Page 201
### 公式与符号修复
- 本页是“第四部分 多智能体强化学习”的分部标题页，不属于本章正文。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 可忽略。

## Page 202
### 公式与符号修复
- OCR 未稳定提取；结合页序可视为分部过渡页，不影响本章总结。

### 图表在讲什么
- 无需纳入本章内容。

### 给总结 agent 的提醒
- 不要把本页内容误并入第 12 章。
