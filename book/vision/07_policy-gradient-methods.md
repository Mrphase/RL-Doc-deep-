# 7 策略梯度方法 视觉补强

- 来源章节：`book/chapters/07_policy-gradient-methods.md`
- 页图目录：`book/page-images/07_policy-gradient-methods`
- 说明：本文件为在失效 Python 环境下补建的等价视觉摘要，公式与图意以页图为准。

## Batch 1

## Page 113
### 公式与符号修复
- 策略函数应写作
  $$
  \pi(a \mid s) \triangleq P(A=a \mid S=s).
  $$
- 书里给出的示例概率是
  $$
  \pi(\text{左} \mid s)=0.5,\qquad
  \pi(\text{右} \mid s)=0.2,\qquad
  \pi(\text{上} \mid s)=0.3.
  $$

### 图表在讲什么
- 图 7.1 是策略网络结构图：输入状态 $s$，先提特征，再经过 softmax，输出每个动作的概率。

### 给总结 agent 的提醒
- 一定要强调：策略网络输出的是概率分布，不是动作价值。
- 本章默认动作空间离散；连续动作控制放到下一章。

## Page 114
### 公式与符号修复
- softmax 输出向量记作 $f$，满足所有元素为正且和为 1。
- 书里的例子是
  $$
  f=[0.2,\,0.1,\,0.7],
  $$
  并对应
  $$
  f_1=\pi(\text{左}\mid s),\qquad
  f_2=\pi(\text{右}\mid s),\qquad
  f_3=\pi(\text{上}\mid s).
  $$

### 图表在讲什么
- 这页在补充图 7.1：图像状态用卷积网络，向量状态用全连接网络。

### 给总结 agent 的提醒
- 这里适合提醒读者：策略网络是“先输出概率，再随机抽样动作”，不是每次都拿最大概率动作。

## Page 115
### 公式与符号修复
- 动作价值函数与状态价值函数分别是
  $$
  Q_{\pi}(s_t,a_t)=E[U_t \mid S_t=s_t,\ A_t=a_t],
  $$
  $$
  V_{\pi}(s_t)=E_{A_t\sim \pi(\cdot \mid s_t;\theta)}[Q_{\pi}(s_t,A_t)].
  $$
- 策略学习目标函数是
  $$
  J(\theta)=E_S[V_{\pi}(S)].
  $$
- 梯度上升更新写作
  $$
  \theta_{\text{new}} \leftarrow \theta_{\text{now}} + \beta \nabla_{\theta} J(\theta_{\text{now}}).
  $$

### 图表在讲什么
- 无独立插图，本页重点是把“学策略”写成一个最大化问题。

### 给总结 agent 的提醒
- 初学者容易把奖励、回报、价值混成一件事，这页要分清：
  - 奖励是一步的反馈。
  - 回报是从现在起未来奖励的总和。
  - 价值是回报的期望。

## Page 116
### 公式与符号修复
- 非严谨版策略梯度定理应写作
  $$
  \frac{\partial J(\theta)}{\partial \theta}
  =
  E_S
  \left[
    E_{A\sim \pi(\cdot \mid S;\theta)}
    \left[
      \frac{\partial \ln \pi(A \mid S;\theta)}{\partial \theta}\,Q_{\pi}(S,A)
    \right]
  \right].
  $$
- 严谨版多出的系数是
  $$
  \frac{1-\gamma^n}{1-\gamma},
  $$
  并要求状态服从稳态分布 $d(\cdot)$。

### 图表在讲什么
- 无图，本页是在提醒读者：教材常用写法是简化版，严格证明还多一个条件和一个系数。

### 给总结 agent 的提醒
- 正文里可以说明“严格版更复杂，但额外常数会被学习率吸收”，不用把数学细节全展开。

## Batch 2

## Page 117
### 公式与符号修复
- 简化证明先从
  $$
  V_{\pi}(s)
  =
  \sum_{a\in \mathcal{A}} \pi(a \mid s;\theta)\,Q_{\pi}(s,a)
  $$
  开始。
- 关键技巧是把
  $$
  \frac{1}{\pi(A \mid S;\theta)}\frac{\partial \pi(A \mid S;\theta)}{\partial \theta}
  $$
  改写成
  $$
  \frac{\partial \ln \pi(A \mid S;\theta)}{\partial \theta}.
  $$

### 图表在讲什么
- 无图，本页重点是所谓 log-derivative trick。

### 给总结 agent 的提醒
- 这里最值得给初学者解释的是：取对数不是花哨，而是为了把“概率的导数”改写成更容易做期望的形式。

## Page 118
### 公式与符号修复
- 递归公式应写作
  $$
  \frac{\partial V_{\pi}(s)}{\partial \theta}
  =
  E_{A\sim \pi(\cdot \mid s;\theta)}
  \left[
    \frac{\partial \ln \pi(A \mid s;\theta)}{\partial \theta}\,Q_{\pi}(s,A)
    + \gamma E_{S'\sim p(\cdot \mid s,A)}
    \left[
      \frac{\partial V_{\pi}(S')}{\partial \theta}
    \right]
  \right].
  $$
- 贝尔曼关系要保留
  $$
  Q_{\pi}(s,a)=E_{S'\sim p(\cdot \mid s,a)}[R(s,a,S')+\gamma V_{\pi}(S')].
  $$

### 图表在讲什么
- 无图，本页是在把“当前时刻梯度”拆成“当前打分 + 未来梯度”。

### 给总结 agent 的提醒
- 正文不用复刻证明，只要点出“证明靠递归展开未来影响”即可。

## Page 119
### 公式与符号修复
- 书里定义了
  $$
  g(s,a;\theta)\triangleq Q_{\pi}(s,a)\frac{\partial \ln \pi(a \mid s;\theta)}{\partial \theta}.
  $$
- 连加形式的核心是
  $$
  \frac{\partial J(\theta)}{\partial \theta}
  =
  E[g(S_1,A_1;\theta)]
  + \gamma E[g(S_2,A_2;\theta)]
  + \cdots
  + \gamma^{n-1}E[g(S_n,A_n;\theta)].
  $$

### 图表在讲什么
- 无图，本页把策略梯度写成整局轨迹上各时刻贡献的加权和。

### 给总结 agent 的提醒
- 这页能帮助解释为什么后面的 REINFORCE 会出现 $\gamma^{t-1}$ 这样的权重。

## Page 120
### 公式与符号修复
- 稳态分布满足
  $$
  \tilde d(s')
  =
  \sum_{s\in \mathcal{S}}
  \sum_{a\in \mathcal{A}}
  p(s' \mid s,a)\,\pi(a \mid s;\theta)\,d(s).
  $$
- 若 $\tilde d(\cdot)=d(\cdot)$，则达到稳态。

### 图表在讲什么
- 无图，本页是在引入“状态长期访问分布”这个严格证明需要的对象。

### 给总结 agent 的提醒
- 正文里只要告诉读者：严格证明要假设状态分布稳定，不必把马尔科夫链证明细节全写出来。

## Page 121
### 公式与符号修复
- 严谨版最终结论是
  $$
  \frac{\partial J(\theta)}{\partial \theta}
  =
  (1+\gamma+\gamma^2+\cdots+\gamma^{n-1})
  E_{S\sim d(\cdot)}
  \left[
    E_{A\sim \pi(\cdot \mid S;\theta)}
    \left[
      \frac{\partial \ln \pi(A \mid S;\theta)}{\partial \theta}\,Q_{\pi}(S,A)
    \right]
  \right].
  $$

### 图表在讲什么
- 无图，本页是完整证明的收束页。

### 给总结 agent 的提醒
- 最好点一句：书里真正想让读者记住的不是证明技巧，而是策略梯度长什么样。

## Batch 3

## Page 122
### 公式与符号修复
- 近似策略梯度时，随机梯度定义为
  $$
  g(s,a;\theta)\triangleq Q_{\pi}(s,a)\nabla_{\theta}\ln \pi(a \mid s;\theta).
  $$
- 它是策略梯度的无偏估计：
  $$
  \nabla_{\theta}J(\theta)
  =
  E_S
  \left[
    E_{A\sim \pi(\cdot \mid S;\theta)}[g(S,A;\theta)]
  \right].
  $$

### 图表在讲什么
- 无图，本页是在告诉读者：虽然精确期望算不出来，但可以采样近似。

### 给总结 agent 的提醒
- 一定要指出目前还差最后一块拼图：$Q_{\pi}(s,a)$ 仍然未知，所以还不能直接用。

## Page 123
### 公式与符号修复
- REINFORCE 用回报
  $$
  U_t=\sum_{k=t}^{n}\gamma^{k-t}R_k
  $$
  的观测值
  $$
  u_t=\sum_{k=t}^{n}\gamma^{k-t}r_k
  $$
  去近似 $Q_{\pi}(s_t,a_t)$。
- 对应随机梯度近似成
  $$
  \tilde g(s_t,a_t;\theta)=u_t\,\nabla_{\theta}\ln \pi(a_t \mid s_t;\theta).
  $$

### 图表在讲什么
- 无图，本页是在把“未知价值”替换成“这一局真实拿到的回报”。

### 给总结 agent 的提醒
- 这里适合强调：REINFORCE 是蒙特卡洛味道很重的方法，直观但方差大。

## Page 124
### 公式与符号修复
- REINFORCE 的更新应写成
  $$
  \theta_{\text{new}}
  \leftarrow
  \theta_{\text{now}}
  +
  \beta
  \sum_{t=1}^{n}
  \gamma^{t-1}
  u_t
  \nabla_{\theta}\ln \pi(a_t \mid s_t;\theta_{\text{now}}).
  $$

### 图表在讲什么
- 无图，本页给出完整训练流程：采一整条轨迹，算所有回报，再统一更新策略网络。

### 给总结 agent 的提醒
- 一定要保留“同策略，不能经验回放”这个限制。
- 还要提醒读者：式子里的 $\gamma^{t-1}$ 来自更严谨的推导，不是凭空多出来的。

## Page 125
### 公式与符号修复
- 本页是在重复强调 REINFORCE 的严格版公式，仍是
  $$
  \nabla_{\theta}J(\theta_{\text{now}})
  \approx
  \sum_{t=1}^{n}
  \gamma^{t-1}
  u_t
  \nabla_{\theta}\ln \pi(a_t \mid s_t;\theta_{\text{now}}).
  $$

### 图表在讲什么
- 无图，本页只是把简化推导和严谨推导对齐。

### 给总结 agent 的提醒
- 正文可一句话带过：数学更严谨后，得到的实用算法仍是同一个 REINFORCE。

## Batch 4

## Page 126
### 公式与符号修复
- 价值网络记作
  $$
  q(s,a;w)\approx Q_{\pi}(s,a).
  $$
- 图 7.2 的例子输出是
  $$
  q(s,\text{左};w)=219,\qquad
  q(s,\text{右};w)=-73,\qquad
  q(s,\text{上};w)=580.
  $$

### 图表在讲什么
- 图 7.2 是价值网络结构图：输入状态，输出每个动作的价值分数。

### 给总结 agent 的提醒
- 这里要明确区分：
  - DQN 近似的是 $Q_{\star}$。
  - 这里的 critic 近似的是当前策略下的 $Q_{\pi}$。

## Page 127
### 公式与符号修复
- actor-critic 用价值网络给出的分数近似策略梯度：
  $$
  \hat g(s,a;\theta)
  \triangleq
  q(s,a;w)\,\nabla_{\theta}\ln \pi(a \mid s;\theta).
  $$
- 策略网络更新是
  $$
  \theta \leftarrow \theta + \beta \hat g(s,a;\theta).
  $$

### 图表在讲什么
- 图 7.3 表示“演员-评委”关系：策略网络负责选动作，价值网络负责打分。

### 给总结 agent 的提醒
- 这一页最重要的直觉是：actor 不直接看一步奖励，而是看 critic 对长期回报的估计。

## Page 128
### 公式与符号修复
- 评委平均打分可写成
  $$
  v(s;\theta)=E_{A\sim \pi(\cdot \mid s;\theta)}[q(s,A;w)].
  $$
- SARSA 风格的 TD 目标与损失是
  $$
  \hat y_t=r_t+\gamma q(s_{t+1},a_{t+1};w),
  $$
  $$
  L(w)=\frac{1}{2}\left[q(s_t,a_t;w)-\hat y_t\right]^2.
  $$
- 梯度写作
  $$
  \nabla_w L(w)=\delta_t \nabla_w q(s_t,a_t;w),
  \qquad
  \delta_t=q(s_t,a_t;w)-\hat y_t.
  $$

### 图表在讲什么
- 无图，本页重点是：critic 不是天生会打分，而是靠 TD 学习不断校准。

### 给总结 agent 的提醒
- 正文里适合提醒：actor-critic 降低了方差，但会引入 critic 估值偏差。

## Page 129
### 公式与符号修复
- 用目标网络改进 critic 时，
  $$
  \hat q_t=q(s_t,a_t;w_{\text{now}}),
  $$
  $$
  \hat q^{-}_{t+1}=q(s_{t+1},\tilde a_{t+1};w^{-}_{\text{now}}),
  $$
  $$
  \hat y_t^{-}=r_t+\gamma \hat q^{-}_{t+1},
  \qquad
  \delta_t=\hat q_t-\hat y_t^{-}.
  $$
- 目标网络软更新为
  $$
  w^{-}_{\text{new}}
  \leftarrow
  \tau w_{\text{new}}+(1-\tau)w^{-}_{\text{now}}.
  $$

### 图表在讲什么
- 无图，本页是在把上一章“目标网络缓解自举偏差”的想法搬到 actor-critic 上。

### 给总结 agent 的提醒
- 这里可以把 actor-critic 和第 5、6 章连起来：actor 用策略梯度，critic 用 SARSA，目标网络负责稳住 critic。

## Page 130
### 公式与符号修复
- 知识点页的四条主线要保留：
  - 策略网络直接输出动作概率。
  - 策略梯度把目标函数的梯度写成 $Q_{\pi}(s,a)\nabla_{\theta}\ln \pi(a \mid s;\theta)$ 的期望。
  - REINFORCE 用回报近似 $Q_{\pi}$。
  - Actor-critic 用价值网络近似 $Q_{\pi}$。

### 图表在讲什么
- 无图，这是全章收束页。

### 给总结 agent 的提醒
- 结尾最好把“REINFORCE 方差大，actor-critic 更实用”点出来。

## Page 131
### 公式与符号修复
- 文献页重点：
  - REINFORCE：Williams，1987。
  - Actor-critic：Barto 等，1983。
  - 策略梯度定理：Marbach 和 Tsitsiklis，1999；Sutton 等，2000。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 正文一般不必展开文献，只需知道这些方法是经典起点，而非今天最强实现。

## Page 132
### 公式与符号修复
- 习题页再次确认：
  - softmax 输出概率和为 1。
  - $\frac{d\ln x}{dx}=\frac{1}{x}$。
  - REINFORCE 的近似包含“采样状态动作”和“用回报代替价值”两层。
  - actor-critic 引入目标网络是为了缓解价值网络偏差。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 习题能反推本章最容易错的点：softmax、对数导数、同策略限制、目标网络作用。
