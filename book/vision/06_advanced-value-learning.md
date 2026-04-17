# 6 价值学习高级技巧 视觉补强

- 来源章节：`book/chapters/06_advanced-value-learning.md`
- 页图目录：`book/page-images/06_advanced-value-learning`

## Batch 1

## Page 89
### 公式与符号修复
- 经验回放数组中的单条经验统一写作
  $$
  (s_t, a_t, r_t, s_{t+1}).
  $$
- 数组大小记作 $b$，书中给出的常见量级是 $10^5 \sim 10^6$。

### 图表在讲什么
- 图 6.1 只是一个先进先出的经验池示意图：新四元组写到尾部，装满以后删掉最旧经验。

### 给总结 agent 的提醒
- 这页要先把全章四个技巧分清：
  - 算法层面：经验回放、优先经验回放、目标网络、双 Q 学习。
  - 网络结构层面：对决网络、噪声网络。
- 书里强调经验回放不是“边收集边立刻更新”，而是先攒够一定数量的样本再开始训练。

## Page 90
### 公式与符号修复
- 相关性很强的相邻经验是
  $$
  (s_t, a_t, r_t, s_{t+1}),
  \qquad
  (s_{t+1}, a_{t+1}, r_{t+1}, s_{t+2}).
  $$

### 图表在讲什么
- 图 6.2 的横轴是样本数量，纵轴是平均回报；图的重点是“重复利用经验”能提升样本效率。

### 给总结 agent 的提醒
- 一定要讲清两个优点：
  - 打破相邻样本的强相关性。
  - 同一条经验可以被重复使用，降低样本开销。
- 这页还要提醒读者区分“样本数量”和“参数更新次数”。

## Page 91
### 公式与符号修复
- 优先经验回放判断样本重要性的核心量是 TD 误差：
  $$
  \delta_j
  \triangleq
  Q(s_j, a_j; w_{\text{now}})
  -
  \left[
    r_j + \gamma \max_{a \in \mathcal{A}} Q(s_{j+1}, a; w_{\text{now}})
  \right].
  $$
- 两种抽样概率写法分别是
  $$
  p_j \propto |\delta_j| + \varepsilon,
  $$
  $$
  p_j \propto \frac{1}{\mathrm{rank}(j)}.
  $$

### 图表在讲什么
- 本页没有独立插图，重点是说明：越难学、越罕见、TD 误差越大的经验，越值得反复抽到。

### 给总结 agent 的提醒
- 这里适合用“自动驾驶里的少数危险场景”举例，帮助初学者理解为什么样本不能一视同仁。
- 还要说明：经验回放只适用于异策略算法，不适用于同策略算法。

## Page 92
### 公式与符号修复
- 非均匀抽样时，对应学习率应改成
  $$
  \alpha_j = \frac{\alpha}{(b p_j)^{\beta}},
  \qquad
  \beta \in (0,1).
  $$
- 旧 TD 误差在数组里保存的是
  $$
  \delta_j
  =
  Q(s_j, a_j; w_{\text{old}})
  -
  \left[
    r_j + \gamma \max_{a \in \mathcal{A}} Q(s_{j+1}, a; w_{\text{old}})
  \right].
  $$

### 图表在讲什么
- 图 6.3 展示的是“经验 + TD 误差 + 抽样概率 + 学习率”一起存在回放数组中。

### 给总结 agent 的提醒
- 这页最容易讲反：抽样概率越大，学习率反而越小。
- 但“被抽到更多次”和“每次步子更小”并不会抵消掉，因为多次更新与一次大更新不是同一回事。

## Page 93
### 公式与符号修复
- 样本被重新取出后，要用当前网络重新计算 TD 误差：
  $$
  \delta_j'
  =
  Q(s_j, a_j; w_{\text{now}})
  -
  \left[
    r_j + \gamma \max_{a \in \mathcal{A}} Q(s_{j+1}, a; w_{\text{now}})
  \right].
  $$

### 图表在讲什么
- 无独立插图，本页重点是“旧优先级不是永久真理，样本被重学后要刷新优先级”。

### 给总结 agent 的提醒
- 不要把优先经验回放写成“永远优先同一批样本”；优先级会随着网络变化而更新。

## Batch 2

## Page 94
### 公式与符号修复
- 原始 Q 学习的 TD 目标写作
  $$
  \hat{y}_j
  =
  r_j + \gamma \max_{a \in \mathcal{A}} Q(s_{j+1}, a; w_{\text{now}}).
  $$
- 对应损失函数是
  $$
  L(w)
  =
  \frac{1}{2}\left[Q(s_j, a_j; w) - \hat{y}_j\right]^2.
  $$

### 图表在讲什么
- 无独立插图，本页是在拆解“自举”为什么会传播偏差。

### 给总结 agent 的提醒
- 一定要把“自举”翻成读者能懂的话：用网络自己的估计去修网络自己的另一个估计。

## Page 95
### 公式与符号修复
- 说明“最大化导致高估”的关键不等式是
  $$
  E[\max(Z_1, \ldots, Z_d)] \ge \max(x_1, \ldots, x_d).
  $$
- 对 DQN 而言，对应写成
  $$
  E_{\varepsilon}
  \left[
    \max_{a \in \mathcal{A}} Q(s, a; w)
  \right]
  \ge
  \max_{a \in \mathcal{A}} Q^{\star}(s, a).
  $$

### 图表在讲什么
- 本页的例子重点不是动作名，而是：即使每个动作的估计都是“平均不偏”，只要一做最大化，结果就会偏高。

### 给总结 agent 的提醒
- 初学者容易误会成“DQN 结构不好”；要明确说高估主要是 Q 学习算法的问题，不是 DQN 网络本身的问题。

## Page 96
### 公式与符号修复
- 目标网络记作
  $$
  Q(s, a; w^{-}).
  $$

### 图表在讲什么
- 这页前半部分在说明“非均匀高估才危险”，后半部分开始引出目标网络。

### 给总结 agent 的提醒
- 需要把“均匀高估”和“非均匀高估”分清：真正会把动作选错的是非均匀高估。
- 目标网络的直觉可以讲成“让老师先别跟着学生一起乱动”。

## Page 97
### 公式与符号修复
- 使用目标网络时，核心量应写成
  $$
  \hat{q}_j = Q(s_j, a_j; w_{\text{now}}),
  $$
  $$
  \hat{q}_{j+1}^{-} = \max_{a \in \mathcal{A}} Q(s_{j+1}, a; w^{-}_{\text{now}}),
  $$
  $$
  \hat{y}_j^{-} = r_j + \gamma \hat{q}_{j+1}^{-},
  \qquad
  \delta_j = \hat{q}_j - \hat{y}_j^{-}.
  $$
- 目标网络的软更新写作
  $$
  w^{-}_{\text{new}}
  \leftarrow
  \tau w_{\text{new}} + (1-\tau) w^{-}_{\text{now}}.
  $$

### 图表在讲什么
- 图 6.4 左右对比的核心是：
  - 原始 Q 学习：自己算目标，再拿目标改自己。
  - 加目标网络：让一个慢更新的副本来算目标。

### 给总结 agent 的提醒
- 目标网络只能缓解自举带来的偏差传播，不能解决“最大化”带来的高估。

## Page 98
### 公式与符号修复
- 原始 Q 学习可以分成“选择 + 求值”两步：
  $$
  a^{\star}
  =
  \arg\max_{a \in \mathcal{A}} Q(s_{j+1}, a; w),
  $$
  $$
  \hat{y}_j
  =
  r_j + \gamma Q(s_{j+1}, a^{\star}; w).
  $$
- 只用目标网络时，两步都交给目标网络：
  $$
  a^{-}
  =
  \arg\max_{a \in \mathcal{A}} Q(s_{j+1}, a; w^{-}),
  $$
  $$
  \hat{y}_j^{-}
  =
  r_j + \gamma Q(s_{j+1}, a^{-}; w^{-}).
  $$
- 双 Q 学习把两步拆开：
  $$
  a^{\star}
  =
  \arg\max_{a \in \mathcal{A}} Q(s_{j+1}, a; w),
  $$
  $$
  \tilde{y}_j
  =
  r_j + \gamma Q(s_{j+1}, a^{\star}; w^{-}).
  $$

### 图表在讲什么
- 本页没有图，重点是“选择动作的人”和“给动作打分的人”不要再是同一个网络。

### 给总结 agent 的提醒
- OCR 中中间有几处 $\gamma$ 容易掉失，摘要时要保留折扣因子。
- 这里最该讲透的是：双 Q 学习不是换了模型，而是改了 TD 目标的算法。

## Page 99
### 公式与符号修复
- 双 Q 学习的 TD 误差写作
  $$
  \delta_j
  =
  Q(s_j, a_j; w_{\text{now}}) - \tilde{y}_j.
  $$
- 目标网络仍然做软更新：
  $$
  w^{-}_{\text{new}}
  \leftarrow
  \tau w_{\text{new}} + (1-\tau) w^{-}_{\text{now}}.
  $$

### 图表在讲什么
- 图 6.5 是三种 TD 算法的对照表：
  - 原始 Q 学习：选择和求值都由 DQN 完成。
  - Q 学习 + 目标网络：选择和求值都由目标网络完成。
  - 双 Q 学习：DQN 负责选择，目标网络负责求值。

### 给总结 agent 的提醒
- 书里的结论很明确：实践里应尽量用双 Q 学习，而不是原始 Q 学习。

## Batch 3

## Page 100
### 公式与符号修复
- 最优优势函数定义为
  $$
  D^{\star}(s, a) \triangleq Q^{\star}(s, a) - V^{\star}(s).
  $$
- 关键分解公式是
  $$
  Q^{\star}(s, a)
  =
  V^{\star}(s) + D^{\star}(s, a) - \max_{a' \in \mathcal{A}} D^{\star}(s, a').
  $$

### 图表在讲什么
- 本页还没有结构图，重点是为对决网络准备“状态价值 + 优势”这两个角色。

### 给总结 agent 的提醒
- 这里要提醒读者：优势不是“动作价值的另一种名字”，而是“这个动作比状态平均水平好多少”。

## Page 101
### 公式与符号修复
- 对决网络的定义是
  $$
  Q(s, a; w)
  \triangleq
  V(s; w_V) + D(s, a; w_D) - \max_{a' \in \mathcal{A}} D(s, a'; w_D).
  $$

### 图表在讲什么
- 图 6.6 的结构要读成：
  - 前面共享特征抽取层。
  - 上支路输出状态价值 $V(s)$。
  - 下支路输出每个动作的优势 $D(s,a)$。
  - 最后再组合成每个动作的 $Q(s,a)$。

### 给总结 agent 的提醒
- 适合保留书里的数值例子，帮助读者看懂“状态价值头输出一个标量，优势头输出一个向量”。

## Page 102
### 公式与符号修复
- 不能直接写成
  $$
  Q(s, a; w) = V(s; w_V) + D(s, a; w_D),
  $$
  否则会出现不唯一性。
- 实际实现常用的稳定形式是
  $$
  Q(s, a; w)
  \triangleq
  V(s; w_V) + D(s, a; w_D)
  - \frac{1}{|\mathcal{A}|}\sum_{a' \in \mathcal{A}} D(s, a'; w_D).
  $$

### 图表在讲什么
- 本页没有图，重点是在解释为什么要减去一项：否则 $V$ 和 $D$ 可以一起漂移却不影响输出。

### 给总结 agent 的提醒
- 这页不要省略“不唯一性”，这是对决网络最难但最关键的点。

## Page 103
### 公式与符号修复
- 对决网络做决策的方式仍然是
  $$
  a_t = \arg\max_{a \in \mathcal{A}} Q(s_t, a; w).
  $$

### 图表在讲什么
- 无图，本页是在收束：对决网络只改网络结构，不改训练目标。

### 给总结 agent 的提醒
- 需要明确说：对决网络不是“另一个 TD 算法”，它和 DQN 共享同一套训练流程，可以直接配合双 Q 学习、经验回放一起用。

## Batch 4

## Page 104
### 公式与符号修复
- 噪声网络的核心替换是
  $$
  w = \mu + \sigma \circ \xi,
  \qquad
  \xi_i \sim \mathcal{N}(0,1).
  $$
- 对单个参数元素来说，
  $$
  w_i = \mu_i + \sigma_i \xi_i.
  $$

### 图表在讲什么
- 图 6.7 想表达的不是复杂结构，而是“每个参数都变成均值 + 标准差乘噪声”。

### 给总结 agent 的提醒
- 对初学者可把它讲成：权重不再是死数，而是在一个可学习分布里抖动。

## Page 105
### 公式与符号修复
- 噪声 DQN 定义为
  $$
  \tilde{Q}(s, a, \xi; \mu, \sigma)
  \triangleq
  Q(s, a; \mu + \sigma \circ \xi).
  $$
- 用噪声 DQN 做行为策略时，
  $$
  a_t = \arg\max_{a \in \mathcal{A}} \tilde{Q}(s_t, a, \xi; \mu, \sigma).
  $$
- 训练目标仍沿用 Q 学习形式：
  $$
  \hat{y}_j
  =
  r_j + \gamma \max_{a \in \mathcal{A}} \tilde{Q}(s_{j+1}, a, \xi'; \mu, \sigma).
  $$

### 图表在讲什么
- 本页重点是：噪声本身就能带来探索，所以可以替代 $\epsilon$-greedy。

### 给总结 agent 的提醒
- 做决策时，书里建议把 $\sigma$ 置零，只保留学到的 $\mu$，这样噪声 DQN 退化成标准 DQN。

## Page 106
### 公式与符号修复
- 训练阶段的核心关系是
  $$
  bq_j = \tilde{Q}(s_j, a_j, \xi; \mu_{\text{now}}, \sigma_{\text{now}}),
  $$
  $$
  \tilde{a}_{j+1}
  =
  \arg\max_{a \in \mathcal{A}}
  \tilde{Q}(s_{j+1}, a, \xi; \mu_{\text{now}}, \sigma_{\text{now}}),
  $$
  $$
  bq^{-}_{j+1}
  =
  \tilde{Q}(s_{j+1}, \tilde{a}_{j+1}, \xi'; \mu^{-}_{\text{now}}, \sigma^{-}_{\text{now}}),
  $$
  $$
  \hat{y}^{-}_{j} = r_j + \gamma bq^{-}_{j+1},
  \qquad
  \delta_j = bq_j - \hat{y}^{-}_{j}.
  $$
- 参数更新与目标网络软更新分别是
  $$
  \mu_{\text{new}}
  \leftarrow
  \mu_{\text{now}} - \alpha_{\mu}\,\delta_j \nabla_{\mu}\tilde{Q}(s_j, a_j, \xi; \mu_{\text{now}}, \sigma_{\text{now}}),
  $$
  $$
  \sigma_{\text{new}}
  \leftarrow
  \sigma_{\text{now}} - \alpha_{\sigma}\,\delta_j \nabla_{\sigma}\tilde{Q}(s_j, a_j, \xi; \mu_{\text{now}}, \sigma_{\text{now}}),
  $$
  $$
  \mu^{-}_{\text{new}}
  \leftarrow
  \tau \mu_{\text{new}} + (1-\tau)\mu^{-}_{\text{now}},
  $$
  $$
  \sigma^{-}_{\text{new}}
  \leftarrow
  \tau \sigma_{\text{new}} + (1-\tau)\sigma^{-}_{\text{now}}.
  $$

### 图表在讲什么
- 无图，本页是 Rainbow 风格组合流程的口语版说明：优先经验回放 + 双 Q 学习 + 对决结构 + 噪声探索一起上。

### 给总结 agent 的提醒
- 正文总结时要强调：这些技巧不是互斥关系，而是可以叠加使用。

## Batch 5

## Page 107
### 公式与符号修复
- 知识点页要保留四条主线：
  - 经验回放提高样本效率，但只适用于异策略算法。
  - 优先经验回放按 TD 误差大小决定关注度。
  - 目标网络和双 Q 学习分别缓解自举传播与最大化高估。
  - 对决网络、噪声网络改的是结构和探索方式，不是价值学习目标本身。

### 图表在讲什么
- 无图，这是本章的官方收束页。

### 给总结 agent 的提醒
- 结尾最好把“为什么这些技巧常一起出现”说出来，为 Rainbow 做铺垫。

## Page 108
### 公式与符号修复
- 相关文献页重点是：
  - 经验回放：Lin 1993。
  - 优先经验回放：Schaul 等，2015。
  - 目标网络：Mnih 等，2015。
  - 双 Q 学习：van Hasselt。
  - 对决网络：Wang 等，2016。
  - 噪声网络：Fortunato 等，2018。

### 图表在讲什么
- 无图，本页说明 Rainbow 是把多种技巧组合起来的结果，还额外用到了 distributional learning。

### 给总结 agent 的提醒
- 如果要点到 Rainbow，说明它是“组合拳”，不是单一新网络。

## Page 109
### 公式与符号修复
- 习题页再次确认：
  - 回放数组满了以后删除最旧样本。
  - 开始更新的阈值应远大于 batch size，但小于数组容量。
  - 优先经验回放看的是 $|\delta|$，不是 $|\hat{y}|$ 或 $|r|$。
  - 抽样概率越大，学习率越小。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 这页可反过来帮助读者抓住本章最容易考错的细节。

## Page 110
### 公式与符号修复
- 习题 8 要点：
  $$
  D^{\star}(s, a) \triangleq Q^{\star}(s, a) - V^{\star}(s).
  $$
- 对所有状态 $s$，
  $$
  \max_{a \in \mathcal{A}} D^{\star}(s, a) = 0.
  $$

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 这一页适合提醒读者：对决网络里“减一项”的直觉，和优势函数最大值等于零这件事是连在一起的。
