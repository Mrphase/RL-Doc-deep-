# 10 连续控制 视觉补强

- 来源章节：`book/chapters/10_continuous-control.md`
- 页图目录：`book/page-images/10_continuous-control`
- 说明：本文件为在失效 Python 环境下补建的等价视觉摘要，公式与图意以页图为准。

## Batch 1

## Page 157
### 公式与符号修复
- 机械臂示例的连续动作空间是
  $$
  A = [0, 360] \times [0, 180].
  $$
- 一个离散化后的网格示例是
  $$
  A' = \{0, 20, 40, \cdots, 360\} \times \{0, 20, 40, \cdots, 180\}.
  $$

### 图表在讲什么
- 图 10.1 左图是一整块连续矩形区域，表示动作可以在区间内任意取值。
- 右图把同一块区域切成规则网格，表示把连续动作离散化后，只能在网格点上选动作。
- 图意核心是：自由度一高，网格点数会爆炸式增长，离散化会很快失控。

### 给总结 agent 的提醒
- 开头一定要先讲“连续控制和离散控制的根本区别是动作空间本身的结构不同”。
- 不要只说“离散化不好”，要点明是维度灾难让它变得不现实。

## Page 158
### 公式与符号修复
- DPG 的策略网络是确定策略
  $$
  a = \mu(s; \theta),
  $$
  其中动作 $a$ 是 $d$ 维向量。
- 价值网络写作
  $$
  q(s, a; w),
  $$
  输入是状态与动作，输出是一个标量评分。

### 图表在讲什么
- 图 10.2 画的是 DPG 的 actor-critic 结构：策略网络根据状态直接输出动作，价值网络给这个动作打分。
- 图 10.3 画的是确定策略网络结构，核心是“输出不再是离散动作概率，而是连续动作向量本身”。

### 给总结 agent 的提醒
- 这里要明确对比前面章节：离散动作策略输出概率，连续动作策略直接输出动作值。
- 很适合把价值网络解释成“评委”，策略网络解释成“演员”。

## Page 159
### 公式与符号修复
- 确定策略可以看成协方差趋于零时的高斯随机策略极限。书里对应的独立高斯形式可整理成
  $$
  \pi(a \mid s; \theta, \sigma)
  =
  \prod_{i=1}^{d}
  \frac{1}{\sqrt{2\pi}\,\sigma_i}
  \exp\!\left(
    -
    \frac{\left[a_i-\hat\mu_i\right]^2}{2\sigma_i^2}
  \right),
  $$
  其中
  $$
  \hat\mu_i = [\mu(s; \theta)]_i.
  $$
- 价值网络近似的是当前策略的动作价值函数
  $$
  q(s, a; w) \approx Q_{\pi}(s, a).
  $$
- 异策略采样时，行为策略可以写成
  $$
  a = \mu(s; \theta_{\text{old}}) + \epsilon,
  \qquad
  \epsilon \in \mathbb{R}^d.
  $$

### 图表在讲什么
- 图 10.4 画的是价值网络结构：状态和动作各自提特征，再拼接起来输出一个实数价值。
- 图意是：critic 并不控制环境，而是专门学习“某个动作在某个状态下值不值得做”。

### 给总结 agent 的提醒
- 一定要说清：经验回放里存的是行为策略采出来的数据，但训练目标围绕的是当前目标策略。
- “确定策略是随机策略的极限情况”这点值得提一下，但不要把正文拖进概率细节。

## Page 160
### 公式与符号修复
- DPG 训练策略网络的目标函数是
  $$
  J(\theta)
  =
  E_S\left[
    q\!\left(S, \mu(S; \theta); w\right)
  \right].
  $$
- 单样本确定策略梯度写作
  $$
  g_j
  \triangleq
  \nabla_{\theta}
  q\!\left(s_j, \mu(s_j; \theta); w\right).
  $$

### 图表在讲什么
- 图 10.5 画的是“收集经验”和“更新神经网络”分开进行的异策略流程。
- 图 10.6 画的是链式依赖：参数 $\theta$ 先影响动作 $a$，再通过价值网络影响评分 $\hat q$。

### 给总结 agent 的提醒
- 这页适合把 DPG 的直觉讲成人话：actor 不直接看回报，而是想办法让 critic 打分更高。
- 要强调异策略的工程优势是可以复用经验回放数据。

## Batch 2

## Page 161
### 公式与符号修复
- 链式法则在这里写成
  $$
  \frac{\partial q}{\partial \theta}
  =
  \frac{\partial a}{\partial \theta}
  \cdot
  \frac{\partial q}{\partial a}.
  $$
- 定理 10.1 的核心公式是
  $$
  \nabla_{\theta}
  q\!\left(s_j, \mu(s_j; \theta); w\right)
  =
  \nabla_{\theta}\mu(s_j; \theta)
  \cdot
  \nabla_a q(s_j, \hat a_j; w),
  $$
  其中
  $$
  \hat a_j = \mu(s_j; \theta).
  $$
- 策略网络更新写作
  $$
  \theta
  \leftarrow
  \theta
  +
  \beta \cdot
  \nabla_{\theta}\mu(s_j; \theta)
  \cdot
  \nabla_a q(s_j, \hat a_j; w).
  $$
- 价值网络的 TD 目标、损失和更新分别是
  $$
  \hat q_j = q(s_j, a_j; w),
  \qquad
  \hat q_{j+1} = q(s_{j+1}, \mu(s_{j+1}; \theta); w),
  $$
  $$
  \hat y_j = r_j + \gamma \hat q_{j+1},
  $$
  $$
  L(w)
  =
  \frac{1}{2}
  \left[
    q(s_j, a_j; w) - \hat y_j
  \right]^2,
  $$
  $$
  \nabla_w L(w)
  =
  (\hat q_j - \hat y_j)\,\nabla_w q(s_j, a_j; w),
  $$
  $$
  w \leftarrow w - \alpha \cdot \nabla_w L(w).
  $$

### 图表在讲什么
- 这一页没有独立新图，重点在于把 actor 更新和 critic 更新的公式并排写全。

### 给总结 agent 的提醒
- 一定要把 DPG 梯度解释成“两段乘起来”：actor 看自己怎样改动作，critic 看动作怎样影响分数。
- 初学者容易混淆 $\hat a_j$ 和回放里的 $a_j$，摘要里最好点破：前者给 actor 用，后者给 critic 用。

## Page 162
### 公式与符号修复
- DPG 的联合训练流程要保留下面几步：
  $$
  \hat a_j = \mu(s_j; \theta_{\text{now}}),
  \qquad
  \hat a_{j+1} = \mu(s_{j+1}; \theta_{\text{now}}),
  $$
  $$
  \hat q_j = q(s_j, a_j; w_{\text{now}}),
  \qquad
  \hat q_{j+1} = q(s_{j+1}, \hat a_{j+1}; w_{\text{now}}),
  $$
  $$
  \hat y_j = r_j + \gamma \hat q_{j+1},
  \qquad
  \delta_j = \hat q_j - \hat y_j,
  $$
  $$
  w_{\text{new}}
  \leftarrow
  w_{\text{now}}
  -
  \alpha \cdot \delta_j \cdot \nabla_w q(s_j, a_j; w_{\text{now}}),
  $$
  $$
  \theta_{\text{new}}
  \leftarrow
  \theta_{\text{now}}
  +
  \beta \cdot
  \nabla_{\theta}\mu(s_j; \theta_{\text{now}})
  \cdot
  \nabla_a q(s_j, \hat a_j; w_{\text{now}}).
  $$

### 图表在讲什么
- 无新图，这页是“原始 DPG 算法清单”。

### 给总结 agent 的提醒
- 书里已经提醒原始 DPG 实际表现并不好，摘要里最好顺势过渡到后面的“为什么需要 TD3”。

## Page 163
### 公式与符号修复
- 价值网络近似的是当前策略的动作价值，而不是一开始就直接近似最优动作价值：
  $$
  q(s, a; w) \approx Q_{\pi}(s, a).
  $$
- 用于训练 critic 的 TD 目标是
  $$
  \hat y_j
  =
  r_j
  +
  \gamma \cdot
  q\!\left(
    s_{j+1},
    \mu(s_{j+1}; \theta_{\text{now}});
    w_{\text{now}}
  \right).
  $$

### 图表在讲什么
- 无图，这页主要是在回答两个概念问题：critic 到底近似谁，以及异策略里“目标策略”和“行为策略”谁更关键。

### 给总结 agent 的提醒
- 一定要点明：虽然数据来自行为策略，但 critic 想学的是目标策略对应的价值函数。
- 这是理解 off-policy actor-critic 的关键，不要略过去。

## Page 164
### 公式与符号修复
- 从价值学习角度看，连续控制的难点在于
  $$
  a_t = \arg\max_{a \in A} Q^{\star}(s_t, a)
  $$
  在连续动作空间里很难直接求。
- DPG 可以理解成对最优动作价值的一种“分解近似”：
  $$
  q\!\left(s, \mu(s; \theta); w\right)
  \approx
  \max_{a \in A} Q^{\star}(s, a),
  $$
  $$
  \mu(s; \theta)
  \approx
  \arg\max_{a \in A} Q^{\star}(s, a).
  $$

### 图表在讲什么
- 无图，这页是在帮读者把 DPG 与 DQN 联系起来：都是价值导向，只是连续动作下不能显式枚举动作。

### 给总结 agent 的提醒
- 很适合把 DPG 解释成“用 actor 代替连续空间里的 argmax 求解器”。
- 这句话能帮读者把 DPG 和 DQN 的联系一下子串起来。

## Page 165
### 公式与符号修复
- DPG 高估问题的核心目标近似是
  $$
  \mu(s; \theta^{\star})
  \approx
  \arg\max_{a \in A} q(s, a; w).
  $$
- 于是训练 critic 时，TD 目标近似带上了一个“隐含最大化”：
  $$
  \hat y_j
  =
  r_j
  +
  \gamma \cdot
  q\!\left(
    s_{j+1},
    \mu(s_{j+1}; \theta);
    w
  \right)
  \approx
  r_j
  +
  \gamma \cdot
  \max_{a_{j+1}} q(s_{j+1}, a_{j+1}; w).
  $$

### 图表在讲什么
- 无图，这页专门分析两类高估来源：最大化偏差和自举偏差传播。

### 给总结 agent 的提醒
- 总结里不要只背“DPG 会高估”，最好指出根因和 DQN 类似：`max` 和 bootstrapping 叠加。
- 这正是 TD3 出场的动机。

## Batch 3

## Page 166
### 公式与符号修复
- 目标网络方案中，需要两个目标网络：
  $$
  q(s, a; w^-),
  \qquad
  \mu(s; \theta^-).
  $$
- 用它们计算 TD 目标：
  $$
  \hat y_j
  =
  r_j
  +
  \gamma \cdot
  q(s_{j+1}, \hat a_{j+1}; w^-),
  \qquad
  \hat a_{j+1} = \mu(s_{j+1}; \theta^-).
  $$
- 截断双 Q 学习使用两个 critic：
  $$
  q(s, a; w_1),
  \qquad
  q(s, a; w_2),
  \qquad
  \mu(s; \theta).
  $$

### 图表在讲什么
- 图 10.7 画的是 4 个网络：目标 actor 与目标 critic 先算 TD 目标，再更新在线 critic 和在线 actor。
- 图 10.8 画的是 6 个网络：两个目标 critic 各算一个目标值，再取较小者更新两个在线 critic。

### 给总结 agent 的提醒
- 这里要明确：TD3 改的是训练技巧，不是神经网络结构本身。
- 两张图最好压成一句直觉：多准备一套“慢一点变化的老师”，再用两个老师里更保守的那个。

## Page 167
### 公式与符号修复
- TD3 的 clipped double Q 目标是
  $$
  \hat a^-_{j+1} = \mu(s_{j+1}; \theta^-),
  $$
  $$
  \hat y_{j,1}
  =
  r_j + \gamma \cdot q(s_{j+1}, \hat a^-_{j+1}; w^-_1),
  $$
  $$
  \hat y_{j,2}
  =
  r_j + \gamma \cdot q(s_{j+1}, \hat a^-_{j+1}; w^-_2),
  $$
  $$
  \hat y_j = \min\{\hat y_{j,1}, \hat y_{j,2}\}.
  $$
- 往目标动作加噪声后变成
  $$
  \hat a^-_{j+1} = \mu(s_{j+1}; \theta^-) + \xi,
  $$
  其中
  $$
  \xi \sim \mathrm{CN}(0, \sigma^2, -c, c).
  $$

### 图表在讲什么
- 图 10.9 左右对比普通正态与截断正态分布。
- 图意是：TD3 故意给目标动作加一小段受限噪声，让 critic 别只盯着一个尖尖的估值峰。

### 给总结 agent 的提醒
- “加噪声”不要讲成纯探索；这里更像是对目标值做平滑，降低 critic 被尖峰误导的风险。
- 截断的作用也要说：防止噪声过大把动作推离合理区间。

## Page 168
### 公式与符号修复
- TD3 初始化目标网络参数：
  $$
  w^-_1 \leftarrow w_1,
  \qquad
  w^-_2 \leftarrow w_2,
  \qquad
  \theta^- \leftarrow \theta.
  $$
- 每轮先更新两个 critic：
  $$
  \hat a^-_{j+1}
  =
  \mu(s_{j+1}; \theta^-_{\text{now}}) + \xi,
  \qquad
  \xi \sim \mathrm{CN}(0, \sigma^2, -c, c),
  $$
  $$
  \hat q^-_{1,j+1}
  =
  q(s_{j+1}, \hat a^-_{j+1}; w^-_{1,\text{now}}),
  \qquad
  \hat q^-_{2,j+1}
  =
  q(s_{j+1}, \hat a^-_{j+1}; w^-_{2,\text{now}}),
  $$
  $$
  \hat y_j
  =
  r_j + \gamma \cdot \min\{\hat q^-_{1,j+1}, \hat q^-_{2,j+1}\},
  $$
  $$
  \delta_{1,j} = \hat q_{1,j} - \hat y_j,
  \qquad
  \delta_{2,j} = \hat q_{2,j} - \hat y_j,
  $$
  $$
  w_{1,\text{new}}
  \leftarrow
  w_{1,\text{now}}
  -
  \alpha \cdot \delta_{1,j} \cdot \nabla_w q(s_j, a_j; w_{1,\text{now}}),
  $$
  $$
  w_{2,\text{new}}
  \leftarrow
  w_{2,\text{now}}
  -
  \alpha \cdot \delta_{2,j} \cdot \nabla_w q(s_j, a_j; w_{2,\text{now}}).
  $$
- 每隔 $k$ 轮再更新一次 actor：
  $$
  \theta_{\text{new}}
  \leftarrow
  \theta_{\text{now}}
  +
  \beta \cdot
  \nabla_{\theta}\mu(s_j; \theta_{\text{now}})
  \cdot
  \nabla_a q(s_j, \hat a_j; w_{1,\text{now}}).
  $$

### 图表在讲什么
- 无新图，这页是 TD3 的主算法页。

### 给总结 agent 的提醒
- 最好把 TD3 的三件套直接列出来：双 critic 取小、目标动作加噪声、actor 延迟更新。
- 这三件事就是本章最重要的工程结论。

## Page 169
### 公式与符号修复
- 目标网络软更新写作
  $$
  \theta^-_{\text{new}}
  \leftarrow
  \tau \theta_{\text{new}} + (1-\tau)\theta^-_{\text{now}},
  $$
  $$
  w^-_{1,\text{new}}
  \leftarrow
  \tau w_{1,\text{new}} + (1-\tau)w^-_{1,\text{now}},
  $$
  $$
  w^-_{2,\text{new}}
  \leftarrow
  \tau w_{2,\text{new}} + (1-\tau)w^-_{2,\text{now}}.
  $$

### 图表在讲什么
- 无图，这页只补完 TD3 算法最后一步。

### 给总结 agent 的提醒
- 可以把软更新解释成“让目标网络慢慢跟上在线网络，而不是瞬间同步”。

## Batch 4

## Page 170
### 公式与符号修复
- 一维高斯随机策略可写成更稳妥的标准形式
  $$
  \pi(a \mid s)
  =
  \frac{1}{\sqrt{2\pi}\,\sigma(s)}
  \exp\!\left(
    -
    \frac{[a-\mu(s)]^2}{2\sigma^2(s)}
  \right).
  $$
- 实做时不直接预测标准差，而是预测方差对数
  $$
  \rho(s; \theta) = \ln \sigma^2(s).
  $$
- 神经网络实际输出的是
  $$
  \mu(s; \theta)
  \qquad \text{和} \qquad
  \rho(s; \theta),
  $$
  并通过
  $$
  \hat \sigma^2 = \exp(\hat \rho)
  $$
  还原方差。

### 图表在讲什么
- 图 10.10 画的是双头网络：同一份状态特征分成两个输出头，一个给均值，一个给方差对数，再做随机采样。

### 给总结 agent 的提醒
- 一定要解释为什么输出的是 $\rho=\ln\sigma^2$ 而不是直接输出 $\sigma$：这样优化时不需要额外保证非负。
- 这里很适合强调“连续控制里的随机策略，不是输出若干离散动作概率，而是输出一个分布参数”。

## Page 171
### 公式与符号修复
- 用均值网络和方差对数网络表达的一维策略函数是
  $$
  \pi(a \mid s; \theta)
  =
  \frac{1}{\sqrt{2\pi \cdot \exp[\rho(s; \theta)]}}
  \exp\!\left(
    -
    \frac{[a-\mu(s; \theta)]^2}{2\exp[\rho(s; \theta)]}
  \right).
  $$
- 对于 $d$ 维动作，独立高斯策略是
  $$
  \pi(a \mid s; \theta)
  =
  \prod_{i=1}^{d}
  \frac{1}{\sqrt{2\pi \cdot \exp[\rho_i(s; \theta)]}}
  \exp\!\left(
    -
    \frac{[a_i-\mu_i(s; \theta)]^2}{2\exp[\rho_i(s; \theta)]}
  \right).
  $$
- 辅助网络定义为
  $$
  f(s, a; \theta)
  =
  -
  \frac{1}{2}
  \sum_{i=1}^{d}
  \left(
    \rho_i(s; \theta)
    +
    \frac{[a_i-\mu_i(s; \theta)]^2}{\exp[\rho_i(s; \theta)]}
  \right).
  $$

### 图表在讲什么
- 图 10.11 画的是辅助网络关系图：输入状态和动作，输出标量 $f(s,a;\theta)$；它的参数其实都来自均值头与方差对数头。

### 给总结 agent 的提醒
- 很关键的一句是：真正训练时并不直接拿 $\pi(a \mid s;\theta)$ 做网络前向，而是改用辅助网络 $f$ 来算梯度。
- 这能减少读者对“策略网络到底有没有显式出现”的困惑。

## Page 172
### 公式与符号修复
- 辅助网络与策略对数概率的关系是
  $$
  f(s, a; \theta) = \ln \pi(a \mid s; \theta) + \mathrm{Constant}.
  $$
- 因而策略梯度可以写成
  $$
  g
  =
  Q_{\pi}(s, a)\,\nabla_{\theta}\ln \pi(a \mid s; \theta)
  =
  Q_{\pi}(s, a)\,\nabla_{\theta} f(s, a; \theta).
  $$
- 在线更新时的采样和更新步骤可整理成
  $$
  \hat \mu = \mu(s; \theta),
  \qquad
  \hat \rho = \rho(s; \theta),
  \qquad
  \hat \sigma^2 = \exp(\hat \rho),
  $$
  $$
  a_i \sim \mathcal{N}(\hat \mu_i, \hat \sigma_i^2),
  \qquad
  a = [a_1, \cdots, a_d],
  $$
  $$
  \theta
  \leftarrow
  \theta
  +
  \beta \cdot \hat q \cdot \nabla_{\theta} f(s, a; \theta),
  \qquad
  \hat q \approx Q_{\pi}(s, a).
  $$

### 图表在讲什么
- 无新图，这页是“为什么辅助网络可以替代 log policy”以及“随机高斯策略怎么做梯度更新”的关键页。

### 给总结 agent 的提醒
- 可以把 $f$ 解释成“去掉常数项后的对数概率”，这样初学者更容易接受。
- 这里也要顺带告诉读者：后面 REINFORCE 和 actor-critic 的差别只在于谁来近似 $Q_{\pi}(s,a)$。

## Page 173
### 公式与符号修复
- 用 REINFORCE 时，梯度近似为
  $$
  g \approx u_t \cdot \nabla_{\theta} f(s, a; \theta),
  $$
  其中
  $$
  u_t = \sum_{k=t}^{T} \gamma^{k-t} r_k.
  $$
- 整条轨迹的参数更新写作
  $$
  \theta_{\text{new}}
  \leftarrow
  \theta_{\text{now}}
  +
  \beta \cdot
  \sum_{t=1}^{n}
  \gamma^{t-1}
  \cdot
  u_t
  \cdot
  \nabla_{\theta} f(s_t, a_t; \theta_{\text{now}}).
  $$
- 这套 REINFORCE 属于同策略，不能做经验回放。

### 图表在讲什么
- 图 10.12 重新给出 actor-critic 中 critic 的结构，和前面的 DPG critic 形式一致：状态、动作分别提特征后拼接。

### 给总结 agent 的提醒
- 这里要提醒读者：高斯策略既可以配 REINFORCE，也可以配 actor-critic；“随机策略”不等于“只能蒙特卡洛更新”。

## Page 174
### 公式与符号修复
- 高斯策略的 actor-critic 版本先计算
  $$
  \hat q_t = q(s_t, a_t; w_{\text{now}}),
  \qquad
  \hat q_{t+1} = q(s_{t+1}, \tilde a_{t+1}; w^-_{\text{now}}),
  $$
  其中 $\tilde a_{t+1}$ 是按当前高斯策略随机采出的“假想动作”。
- TD 目标与误差是
  $$
  \hat y_t = r_t + \gamma \cdot \hat q_{t+1},
  \qquad
  \delta_t = \hat q_t - \hat y_t.
  $$
- critic、actor、目标网络的更新分别是
  $$
  w_{\text{new}}
  \leftarrow
  w_{\text{now}}
  -
  \alpha \cdot \delta_t \cdot \nabla_w q(s_t, a_t; w_{\text{now}}),
  $$
  $$
  \theta_{\text{new}}
  \leftarrow
  \theta_{\text{now}}
  +
  \beta \cdot \hat q_t \cdot \nabla_{\theta} f(s_t, a_t; \theta_{\text{now}}),
  $$
  $$
  w^-_{\text{new}}
  \leftarrow
  \tau \cdot w_{\text{new}} + (1-\tau)\cdot w^-_{\text{now}}.
  $$

### 图表在讲什么
- 无图，这页是随机高斯策略的标准 actor-critic 算法页。

### 给总结 agent 的提醒
- 摘要里要顺手提醒：书里也说标准 actor-critic 不如 A2C，别让读者误以为这是最推荐的最终方案。

## Page 175
### 公式与符号修复
- 知识点页要保留的主线：
  - 连续控制若强行离散化，会在高自由度下遭遇维度灾难。
  - DPG 用确定策略和 critic 做连续控制，但会遭遇高估问题。
  - TD3 通过双 critic、目标动作加噪声、延迟更新显著改进 DPG。
  - 高斯策略用均值头和方差对数头描述动作分布，并可配 REINFORCE 或 actor-critic 训练。

### 图表在讲什么
- 无图，这是全章收束页。

### 给总结 agent 的提醒
- 很适合在正文结尾把本章分成两条路线并排讲：确定策略路线（DPG/TD3）和随机策略路线（Gaussian policy）。

## Page 176
### 公式与符号修复
- 本页主要是相关文献，无新增核心公式。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 若正文要提扩展阅读，可以轻提 DDPG、TD3、SAC 是这一方向的代表方法，但不必展开文献史。
