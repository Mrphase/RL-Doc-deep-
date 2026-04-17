# 4 DQN 与 Q 学习 视觉补强

- 来源章节：`book/chapters/04_dqn-and-q-learning.md`
- 页图目录：`book/page-images/04_dqn-and-q-learning`

## Batch 1

## Page 59
### 公式与符号修复
- 最优动作价值函数写作
  $$
  Q_{\pi}(s_t, a_t)=E[U_t \mid S_t=s_t, A_t=a_t].
  $$
- 最优动作价值函数写作
  $$
  Q_{\star}(s_t, a_t)=\max_{\pi} Q_{\pi}(s_t, a_t),
  \qquad
  \forall s_t \in \mathcal{S},\ a_t \in \mathcal{A}.
  $$
- 折扣回报应保持为
  $$
  U_t = R_t + \gamma R_{t+1} + \gamma^2 R_{t+2} + \cdots + \gamma^{n-t} R_n.
  $$

### 图表在讲什么
- 本页没有图，核心是在把“先知式的 $Q_{\star}$”和“当前状态该选哪个动作”连起来。

### 给总结 agent 的提醒
- 要把 $Q_{\star}$ 讲成“给每个动作打未来总收益上界分数的函数”，这样 DQN 的动机才自然。
- 本页的重点不是证明，而是“为什么只要知道 $Q_{\star}$ 就能做控制”。

## Page 60
### 公式与符号修复
- 图 4.1 的结构是：输入状态 $s$，经卷积网络与全连接网络，输出各动作的 $Q$ 值。
- 动作空间例子明确写作
  $$
  \mathcal{A} = \{\text{左}, \text{右}, \text{上}\},\qquad |\mathcal{A}| = 3.
  $$
- 输出向量应写成
  $$
  \hat{q}_1 = Q(s,\text{左};w)=370,\qquad
  \hat{q}_2 = Q(s,\text{右};w)=-21,\qquad
  \hat{q}_3 = Q(s,\text{上};w)=610.
  $$
- 梯度定义应写成
  $$
  \nabla_w Q(s,a;w) \triangleq \frac{\partial Q(s,a;w)}{\partial w}.
  $$

### 图表在讲什么
- 图 4.1 不是在讲网络细节，而是在强调 DQN 输出的是“所有离散动作的价值向量”，不是单个概率。

### 给总结 agent 的提醒
- 一定要讲清：常写的 $Q(s,a;w)$ 是向量中的一个元素，而整个网络实际一次会输出所有动作的分数。
- 读者最容易误以为 DQN 输出动作概率，本页要明确纠正。

## Page 61
### 公式与符号修复
- 驾车模型是
  $$
  \hat{q} \triangleq Q(s,d;w).
  $$
- 例子中的监督目标是
  $$
  s=\text{“北京”},\qquad d=\text{“上海”},\qquad \hat{q}=14,\qquad y=16.
  $$
- 损失函数与梯度写作
  $$
  L(w)=\frac{1}{2}\bigl[Q(s,d;w)-y\bigr]^2,
  $$
  $$
  \nabla_w L(w) = (\hat{q}-y)\cdot \nabla_w Q(s,d;w).
  $$
- 参数更新写作
  $$
  w \leftarrow w - \alpha \cdot \nabla_w L(w).
  $$

### 图表在讲什么
- 图 4.2 用北京到上海的总车程，把“预测值”和“真实标签”放在一张图里，等价于普通监督学习。

### 给总结 agent 的提醒
- 这一节是 TD 的铺垫，要让读者先接受“有终点标签时，梯度下降很好懂”。
- 这里可以明确说：这还不是强化学习难点，只是熟悉损失函数和更新方式。

## Page 62
### 公式与符号修复
- 新的中途预测写作
  $$
  \hat{q}' \triangleq Q(\text{“济南”}, \text{“上海”}; w)=11.
  $$
- 已观测到的中途耗时写作
  $$
  r = 4.5.
  $$
- TD 目标应写作
  $$
  \hat{y} \triangleq r + \hat{q}' = 4.5 + 11 = 15.5.
  $$
- 基于 TD 目标的损失应写作
  $$
  L(w)=\frac{1}{2}\bigl[Q(\text{“北京”}, \text{“上海”}; w)-\hat{y}\bigr]^2.
  $$

### 图表在讲什么
- 图 4.3 的关键信息是：即使旅途没完成，只要观测到了“前半程真实耗时”和“后半程最新估计”，就能得到更可靠的新目标。

### 给总结 agent 的提醒
- 这里要把 TD 目标讲成“半真实、半预测”的折中值。
- 不要只给公式，要把“没走完全程也能更新”的直觉讲明白。

## Page 63
### 公式与符号修复
- 求梯度时把 $\hat{y}$ 视为常数，得到
  $$
  \nabla_w L(w)= (\hat{q}-\hat{y}) \cdot \nabla_w Q(\text{“北京”},\text{“上海”};w).
  $$
- TD 误差定义为
  $$
  \delta = \hat{q}-\hat{y}=14-15.5=-1.5.
  $$
- 更新式应写作
  $$
  w \leftarrow w - \alpha \cdot \delta \cdot \nabla_w Q(\text{“北京”},\text{“上海”};w).
  $$
- 另一种解释是模型把“北京到济南”估成
  $$
  \hat{q}-\hat{q}' = 14-11=3,
  $$
  真实观测是
  $$
  r = 4.5,
  $$
  所以
  $$
  \delta = 3-4.5=-1.5.
  $$

### 图表在讲什么
- 本页没有独立图，重点是把 TD 误差重新解释成“局部路段的估计误差”。

### 给总结 agent 的提醒
- 这页很适合帮读者建立直觉：TD 误差不是神秘新量，本质就是“模型估计减去更可靠的新观测”。
- 脚注强调了一个关键技巧：求梯度时忽略目标对 $w$ 的依赖。

## Batch 2

## Page 64
### 公式与符号修复
- 回报递推关系写作
  $$
  U_t = R_t + \gamma U_{t+1}.
  $$
- 最优动作价值函数定义写作
  $$
  Q_{\star}(s_t, a_t)=\max_{\pi} E[U_t \mid S_t=s_t, A_t=a_t].
  $$
- 视觉页中高亮的定理应写成
  $$
  Q_{\star}(s_t, a_t)
  =
  E_{S_{t+1}\sim p(\cdot \mid s_t,a_t)}
  \left[
    R_t + \gamma \max_{A \in \mathcal{A}} Q_{\star}(S_{t+1}, A)
    \mid S_t=s_t, A_t=a_t
  \right].
  $$
- 蒙特卡洛近似后的核心关系是
  $$
  Q_{\star}(s_t, a_t) \approx r_t + \gamma \max_{a \in \mathcal{A}} Q_{\star}(s_{t+1}, a).
  $$

### 图表在讲什么
- 本页没有图，重点是把“贝尔曼方程”变成后续 TD 更新的理论来源。

### 给总结 agent 的提醒
- 总结时不必完整推导，但一定要讲一句：Q 学习不是拍脑袋，而是从最优贝尔曼方程近似出来的。

## Page 65
### 公式与符号修复
- 图 4.4 上半部分是“北京 -> 济南 -> 上海”的驾车类比，下半部分是 DQN 对应关系。
- 用神经网络替换 $Q_{\star}$ 后，关键近似是
  $$
  Q(s_t, a_t; w)
  \approx
  r_t + \gamma \max_{a \in \mathcal{A}} Q(s_{t+1}, a; w).
  $$
- 其中应标注
  $$
  \hat{q}_t \triangleq Q(s_t, a_t; w),
  \qquad
  \hat{y}_t \triangleq r_t + \gamma \max_{a \in \mathcal{A}} Q(s_{t+1}, a; w).
  $$
- 损失与梯度写作
  $$
  L(w)=\frac{1}{2}\bigl[Q(s_t,a_t;w)-\hat{y}_t\bigr]^2,
  $$
  $$
  \nabla_w L(w)= (\hat{q}_t-\hat{y}_t)\cdot \nabla_w Q(s_t,a_t;w).
  $$
- 最终更新式是
  $$
  w \leftarrow w - \alpha \cdot \delta_t \cdot \nabla_w Q(s_t,a_t;w),
  \qquad
  \delta_t = \hat{q}_t - \hat{y}_t.
  $$

### 图表在讲什么
- 图 4.4 是整章最重要的桥梁图：把“开车时间”故事和“DQN 的 TD 更新”一一对应。

### 给总结 agent 的提醒
- 一定要保留“当前预测不含事实，TD 目标含有刚观测到的奖励，因此更可信”这个判断。
- 这张图最适合帮助初学者把抽象公式还原成直觉。

## Page 66
### 公式与符号修复
- DQN 训练使用的四元组是
  $$
  (s_t, a_t, r_t, s_{t+1}).
  $$
- TD 目标与 TD 误差写作
  $$
  \hat{y}_t = r_t + \gamma \max_{a \in \mathcal{A}} Q(s_{t+1}, a; w),
  \qquad
  \delta_t = \hat{q}_t - \hat{y}_t.
  $$
- 行为策略常写成 $\epsilon$-greedy：
  $$
  a_t =
  \begin{cases}
  \arg\max_a Q(s_t, a; w), & \text{以概率 } (1-\epsilon), \\
  \text{均匀抽取 } \mathcal{A} \text{ 中的一个动作}, & \text{以概率 } \epsilon.
  \end{cases}
  $$
- 经验回放数组对应轨迹切片：
  $$
  s_1, a_1, r_1, s_2, a_2, r_2, \cdots, s_n, a_n, r_n.
  $$

### 图表在讲什么
- 本页没有插图，重点在于把训练拆成两条线：收集数据、更新参数。

### 给总结 agent 的提醒
- 这里要明确说：控制环境的策略和训练 DQN 的目标可以分开，这为后面的异策略埋下伏笔。
- 经验回放要讲成“把四元组存下来，之后反复抽样复用”。

## Page 67
### 公式与符号修复
- 图 4.5 是 $Q_{\star}$ 的表格表示，3 行对应 3 种状态，4 列对应 4 种动作。
- 表格决策公式写作
  $$
  a_t = \arg\max_{a \in \mathcal{A}} Q_{\star}(s_t, a).
  $$
- 这一页的推导从
  $$
  Q_{\star}(s_t,a_t)
  =
  E_{S_{t+1}\sim p(\cdot \mid s_t,a_t)}
  \left[
    R_t + \gamma \max_{A \in \mathcal{A}} Q_{\star}(S_{t+1}, A)
    \mid S_t=s_t, A_t=a_t
  \right]
  $$
  出发。
- 对右边做单步近似后得到
  $$
  r_t + \gamma \max_{a \in \mathcal{A}} Q_{\star}(s_{t+1}, a).
  $$

### 图表在讲什么
- 图 4.5 用一个小表格让读者看到：当状态和动作都是有限离散集合时，Q 函数可以直接存成查表结构。

### 给总结 agent 的提醒
- 本页要把“DQN 是表格 Q 学习的函数逼近版本”讲出来。
- 对初学者来说，先理解表格算法，再回头看 DQN 会更顺。

## Page 68
### 公式与符号修复
- 表格形式的 TD 目标写作
  $$
  \hat{y}_t \triangleq r_t + \gamma \max_{a \in \mathcal{A}} \tilde{Q}(s_{t+1}, a).
  $$
- 表格更新式应写成
  $$
  \tilde{Q}(s_t, a_t)
  \leftarrow
  (1-\alpha)\tilde{Q}(s_t,a_t)+\alpha \hat{y}_t.
  $$
- 也可以写成
  $$
  \tilde{Q}_{\text{new}}(s_j,a_j)
  \leftarrow
  \tilde{Q}_{\text{now}}(s_j,a_j)-\alpha \cdot \delta_j,
  \qquad
  \delta_j=\hat{q}_j-\hat{y}_j.
  $$
- 行为策略仍然可以用 $\epsilon$-greedy。

### 图表在讲什么
- 本页没有独立插图，重点是“把神经网络梯度更新，改成直接改表中一个元素”。

### 给总结 agent 的提醒
- 这里很适合用一句话帮助读者记忆：表格 Q 学习就是“不更新参数向量，而是更新一格数值”。

## Page 69
### 公式与符号修复
- 目标策略是确定性的 DQN 决策：
  $$
  a_t = \arg\max_a Q(s_t,a;w).
  $$
- 行为策略依旧可以写成 $\epsilon$-greedy。
- 经验回放数组中存的是四元组
  $$
  (s_t, a_t, r_t, s_{t+1}).
  $$

### 图表在讲什么
- 图 4.6 画的是同策略：收集经验和训练目标使用同一个策略。
- 图 4.7 画的是异策略：行为策略负责收集经验，目标策略负责被训练，中间靠经验回放数组连接。

### 给总结 agent 的提醒
- 这一页的核心不是定义术语，而是解释“为什么经验回放天然更适合异策略”。
- 需要明确：异策略不等于一定更好，只是允许复用旧经验。

## Batch 3

## Page 70
### 公式与符号修复
- 本页是知识点收束页，没有新的复杂公式。
- 需要保留的术语有：DQN、TD 目标、TD 误差、Q 学习、经验回放、同策略、异策略。

### 图表在讲什么
- 无图，主要把本章五个核心结论打包收尾。

### 给总结 agent 的提醒
- 总结正文可以按这页的顺序收束：DQN 是什么，TD 做什么，Q 学习怎么更新，经验回放为什么成立，同策略和异策略怎么区分。

## Page 71
### 公式与符号修复
- 本页是相关文献页，无关键公式。

### 图表在讲什么
- 无图，重点是时间线：Q 学习早于 DQN，目标网络和经验回放是后续改进的重要方向。

### 给总结 agent 的提醒
- 正文通常不必展开文献，只要顺手提一句“原始 DQN 只是起点，后面还会加目标网络等稳定技巧”即可。

## Page 72
### 公式与符号修复
- 习题页中再次出现 $Q_{\star}$、动作空间 $\mathcal{A}$、表格查找和 TD 目标的概念。

### 图表在讲什么
- 图 4.8 仍然是表格型 $Q_{\star}$ 的例子。

### 给总结 agent 的提醒
- 习题内容说明本章最常考的是：DQN 近似谁、表格中如何选动作、TD 目标怎么算。

## Page 73
### 公式与符号修复
- 习题第 5 题对应
  $$
  \hat{y}=6+12=18,
  \qquad
  |\delta| = |20-18| = 2.
  $$
- 同策略与异策略是否允许经验回放，是本页的重点判断题。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 如果正文要加“自测题式提醒”，这页最适合用来强调 TD 目标和经验回放。

## Page 74
### 公式与符号修复
- 本页为空白页，无新信息。

### 图表在讲什么
- 无。

### 给总结 agent 的提醒
- 总结正文无需提及。
