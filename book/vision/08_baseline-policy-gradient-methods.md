# 8 带基线的策略梯度方法 视觉补强

- 来源章节：`book/chapters/08_baseline-policy-gradient-methods.md`
- 页图目录：`book/page-images/08_baseline-policy-gradient-methods`
- 说明：本文件为在失效 Python 环境下补建的等价视觉摘要，公式与图意以页图为准。

## Batch 1

## Page 133
### 公式与符号修复
- 本章先回顾策略梯度定理：
  $$
  \nabla_{\theta} J(\theta)
  =
  E_S
  \left[
    E_{A\sim \pi(\cdot \mid S;\theta)}
    \left[
      Q_{\pi}(S,A)\,\nabla_{\theta}\ln \pi(A \mid S;\theta)
    \right]
  \right].
  $$
- 带基线后的定理应写作
  $$
  \nabla_{\theta} J(\theta)
  =
  E_S
  \left[
    E_{A\sim \pi(\cdot \mid S;\theta)}
    \left[
      \left(Q_{\pi}(S,A)-b\right)\nabla_{\theta}\ln \pi(A \mid S;\theta)
    \right]
  \right].
  $$
- 关键条件是：基线 $b$ 不能依赖动作 $A$，但可以依赖状态，例如 $b=V_{\pi}(S)$。

### 图表在讲什么
- 无独立插图，这页重点是“减去一个不依赖动作的基线，不会改变期望梯度，但会影响方差”。

### 给总结 agent 的提醒
- 一定要明确：基线的作用不是改目标，而是降方差。
- 可以把“期望不变、单次更新更稳”讲成全章第一主线。

## Page 134
### 公式与符号修复
- 单样本随机梯度写作
  $$
  g_b(s,a;\theta)
  =
  \left[Q_{\pi}(s,a)-b\right]\nabla_{\theta}\ln \pi(a \mid s;\theta).
  $$
- 它仍是无偏估计：
  $$
  E_{S,A}[g_b(S,A;\theta)] = \nabla_{\theta} J(\theta).
  $$
- 书里强调真正变化的是方差，而不是偏差；若 $b$ 接近动作价值关于动作的均值，方差会更小，因此常取
  $$
  b = V_{\pi}(s).
  $$

### 图表在讲什么
- 图 8.1 左图画的是三个动作的原始动作价值，右图画的是减去基线后的数值。
- 数值例子是：原始值约为 $80,-20,180$；减去基线 $b=60$ 后变成 $20,-80,120$。

### 给总结 agent 的提醒
- 要把“相对大小没变，所以决策倾向没变”讲清楚。
- 这里很适合解释为什么 baseline 不会改变哪个动作更值得鼓励。

## Page 135
### 公式与符号修复
- 这一页没有新公式，重点是继续解释
  $$
  \left[Q_{\pi}(s_t,a_t)-b\right]\nabla_{\theta}\ln \pi(a_t \mid s_t;\theta)
  $$
  仍然保留了动作优劣的相对关系。

### 图表在讲什么
- 仍在承接图 8.1：给所有动作统一减去同一个常数，只会平移纵轴，不会改变排序。

### 给总结 agent 的提醒
- 初学者容易误会“减了基线就把信号减弱了”；要强调它只是重新居中，并没有改掉谁更好谁更差。

## Page 136
### 公式与符号修复
- 带基线的 REINFORCE 使用状态价值作为基线：
  $$
  g(s,a;\theta)
  =
  \left[Q_{\pi}(s,a)-V_{\pi}(s)\right]\nabla_{\theta}\ln \pi(a \mid s;\theta).
  $$
- 实做时用回报 $u$ 代替 $Q_{\pi}(s,a)$，用价值网络 $v(s;w)$ 代替 $V_{\pi}(s)$：
  $$
  \tilde g(s,a;\theta)
  =
  \left[u-v(s;w)\right]\nabla_{\theta}\ln \pi(a \mid s;\theta).
  $$
- 参数更新写作
  $$
  \theta \leftarrow \theta + \beta \tilde g(s,a;\theta).
  $$

### 图表在讲什么
- 图 8.2 是策略网络结构图：输入状态，经过特征抽取与 softmax，输出动作概率。
- 图 8.3 是价值网络结构图：输入状态，输出一个标量价值，作为基线。

### 给总结 agent 的提醒
- 这里要明确区分：本节的价值网络输出的是状态价值，不是动作价值。
- 可以提醒读者：策略网络和价值网络常共享前面的卷积层。

## Page 137
### 公式与符号修复
- 对一条完整轨迹，回报定义为
  $$
  u_t = \sum_{k=t}^{n} \gamma^{k-t} r_k.
  $$
- 价值网络预测记作
  $$
  \hat v_t = v(s_t; w).
  $$
- 策略网络近似梯度是
  $$
  \tilde g(s_t,a_t;\theta)
  =
  (u_t-\hat v_t)\nabla_{\theta}\ln \pi(a_t \mid s_t;\theta).
  $$
- 价值网络拟合的是状态价值的期望，因此损失函数是
  $$
  L(w)
  =
  \frac{1}{2n}\sum_{t=1}^{n}\left[v(s_t;w)-u_t\right]^2.
  $$

### 图表在讲什么
- 无独立插图，这页重点是把“策略网络靠梯度上升、价值网络靠回归”并排写清楚。

### 给总结 agent 的提醒
- 一定要指出：带基线的 REINFORCE 仍然不是 actor-critic，因为真正教策略网络的是回报 $u_t$，不是价值网络本身。

## Page 138
### 公式与符号修复
- 本页把带基线的 REINFORCE 训练流程拆成 8 步。
- 其中误差定义为
  $$
  \delta_t = \hat v_t - u_t.
  $$
- 价值网络更新应写成
  $$
  w_{\text{new}}
  \leftarrow
  w_{\text{now}}
  -
  \alpha \sum_{t=1}^{n} \delta_t \nabla_w v(s_t; w_{\text{now}}).
  $$
- 策略网络更新写成
  $$
  \theta_{\text{new}}
  \leftarrow
  \theta_{\text{now}}
  -
  \beta \sum_{t=1}^{n} \gamma^{t-1}\delta_t
  \nabla_{\theta}\ln \pi(a_t \mid s_t; \theta_{\text{now}}).
  $$
- 之所以前面是负号，是因为
  $$
  -\delta_t = u_t - \hat v_t,
  $$
  正好对应策略梯度里想要的优势信号。

### 图表在讲什么
- 无图，这页是完整算法页。

### 给总结 agent 的提醒
- 这里很适合把 $\delta_t$ 解释成“实际回报减去事先预期”的符号化版本。
- OCR 容易把正负号和帽子弄乱，摘要时要特别小心。

## Batch 2

## Page 139
### 公式与符号修复
- A2C 的核心公式是
  $$
  g(s,a;\theta)
  =
  \left[Q_{\pi}(s,a)-V_{\pi}(s)\right]\nabla_{\theta}\ln \pi(a \mid s;\theta).
  $$
- 其中
  $$
  A_{\pi}(s,a)\triangleq Q_{\pi}(s,a)-V_{\pi}(s)
  $$
  就是优势函数。

### 图表在讲什么
- 无独立插图，这页在告诉读者：A2C 名字里的 advantage，就是“动作价值减状态价值”。

### 给总结 agent 的提醒
- 最好把 A2C 和上一节区分清楚：两者都用策略网络和价值网络，但训练两张网的方法不同。

## Page 140
### 公式与符号修复
- A2C 里价值网络从贝尔曼方程出发，构造 TD 目标：
  $$
  \hat y_t \triangleq r_t + \gamma v(s_{t+1}; w).
  $$
- 定义当前预测
  $$
  \hat v_t \triangleq v(s_t; w),
  $$
  则 TD 误差是
  $$
  \delta_t \triangleq \hat v_t - \hat y_t.
  $$
- 价值网络损失可写成
  $$
  L(w)=\frac{1}{2}\left[\hat v_t-\hat y_t\right]^2.
  $$
- 策略网络的近似梯度写成
  $$
  \tilde g(s_t,a_t;\theta)
  \triangleq
  -\delta_t \nabla_{\theta}\ln \pi(a_t \mid s_t;\theta).
  $$

### 图表在讲什么
- 无独立插图，这页是 A2C 的核心推导页：critic 先产生 TD 误差，再把这个误差信号交给 actor。

### 给总结 agent 的提醒
- 要把“TD 目标比当前预测更可靠”解释成：它部分包含真实奖励，所以更像一个短期老师。
- 这里是全章最值得讲透的因果链。

## Page 141
### 公式与符号修复
- A2C 单步流程的关键量是
  $$
  \hat v_t = v(s_t; w_{\text{now}}),\qquad
  \hat v_{t+1} = v(s_{t+1}; w_{\text{now}}),
  $$
  $$
  \hat y_t = r_t + \gamma \hat v_{t+1},
  \qquad
  \delta_t = \hat v_t - \hat y_t.
  $$
- 更新公式应写作
  $$
  w_{\text{new}}
  \leftarrow
  w_{\text{now}} - \alpha\,\delta_t \nabla_w v(s_t; w_{\text{now}}),
  $$
  $$
  \theta_{\text{new}}
  \leftarrow
  \theta_{\text{now}} - \beta\,\delta_t \nabla_{\theta}\ln \pi(a_t \mid s_t;\theta_{\text{now}}).
  $$

### 图表在讲什么
- 图 8.4 是“环境 - 策略网络（演员） - 价值网络（评委）”关系图。
- 图意是：演员给出动作，环境返回奖励和下一状态，评委根据前后状态和奖励算出 TD 误差，再用它指导演员改进。

### 给总结 agent 的提醒
- 这里要正面回答一个常见困惑：价值网络明明没看到动作本身，为什么还能评价动作好坏。
- 关键解释是：动作已经影响了奖励和下一状态，所以会体现在 TD 目标里。

## Page 142
### 公式与符号修复
- 用目标网络改进 A2C 时，目标网络记作
  $$
  v(s; w^{-}).
  $$
- 它给出下一状态的估值
  $$
  \hat v^{-}_{t+1}=v(s_{t+1}; w^{-}_{\text{now}}),
  $$
  对应 TD 目标变成
  $$
  \hat y^{-}_t = r_t + \gamma \hat v^{-}_{t+1}.
  $$
- TD 误差改成
  $$
  \delta_t = \hat v_t - \hat y^{-}_t.
  $$
- 目标网络软更新应写作
  $$
  w^{-}_{\text{new}}
  \leftarrow
  \tau w_{\text{new}} + (1-\tau) w^{-}_{\text{now}},
  \qquad
  \tau \in (0,1).
  $$

### 图表在讲什么
- 无图，这页是在把第 6 章“目标网络缓解自举”的思想搬进 A2C。

### 给总结 agent 的提醒
- 可以提醒读者：A2C 里的目标网络不是必须组件，但它体现了“让出题的人慢一点变”的稳训练思路。

## Page 143
### 公式与符号修复
- 引理 8.2 的结论是：若 $b$ 不依赖动作，则
  $$
  E_{A\sim \pi(\cdot \mid s;\theta)}
  \left[
    b\,\frac{\partial \ln \pi(A \mid s;\theta)}{\partial \theta}
  \right]
  = 0.
  $$
- 证明的关键步骤是
  $$
  \sum_{a\in \mathcal{A}} \pi(a \mid s;\theta) = 1
  $$
  对参数求导得到 0。

### 图表在讲什么
- 无图，本页是带基线策略梯度定理的数学证明页。

### 给总结 agent 的提醒
- 正文可以只给直觉：所有动作概率加起来恒等于 1，所以“与动作无关的基线项”在求和后会抵消掉。
- 不必把整段证明原样搬进总结，但要说出为什么 baseline 不改期望。

## Batch 3

## Page 144
### 公式与符号修复
- 知识点页的三条主线要保留：
  - 在策略梯度里加入基线可以显著降低方差，常用 $b=V_{\pi}(s)$。
  - 带基线的 REINFORCE 用回报训练 actor，用回归训练状态价值基线。
  - A2C 用 TD 误差同时更新策略网络和价值网络。

### 图表在讲什么
- 无图，这是全章收束页。

### 给总结 agent 的提醒
- 结尾最好把“REINFORCE with baseline”和“A2C”的联系与差别并排讲清楚。

## Page 145
### 公式与符号修复
- 习题 1 的关键点：$Q^{\star}(s,a)$ 依赖动作 $a$，所以不能作 baseline。
- 习题 2 的关键点：带基线的 REINFORCE 不是 actor-critic，因为价值网络并不直接给 actor 提供训练目标。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 这页刚好能帮助正文强调两个最易混淆点：
  - baseline 必须与动作无关；
  - “有策略网 + 有价值网”不自动等于 actor-critic。

## Page 146
### 公式与符号修复
- 本页为空白收尾页，无新增公式。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 无额外提醒。
