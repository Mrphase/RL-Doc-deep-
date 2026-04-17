# 16 非合作关系设定下的多智能体强化学习 视觉补强

- 来源章节：`book/chapters/16_competitive-multi-agent-rl.md`
- 页图目录：`book/page-images/16_competitive-multi-agent-rl`
- 说明：原始 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/16_competitive-multi-agent-rl.md` 调用因失效的 Store Python 绑定未能启动，本文件按页图手工补建；公式、图意与符号以页图为准。

## Batch 1

## Page 247
### 公式与符号修复
- 图 16.1 是本章总符号表，明确写出
  $$
  S = [O^1, O^2, \cdots, O^m],
  \qquad
  A = [A^1, A^2, \cdots, A^m].
  $$
- 在非合作关系下，每个智能体各自对应一份量：
  $$
  R^i,\ U^i,\ Q_\pi^i,\ V_\pi^i,\ J^i.
  $$
- 页图没有任何“这些量彼此相等”的标记；和上一章完全合作的设定不同，这里默认它们不共享。

### 图表在讲什么
- 图 16.1 把“状态是共享环境层面的量、观测和动作是每个智能体各自一份、奖励和目标函数也各自一份”同时摆在一张图里。

### 给总结 agent 的提醒
- 开头一定要先把“本章和上一章最大的差别不是人数，而是目标不再一致”说清楚。
- 符号解释里最好点名：状态 $S$ 是整体局面，$O^i$ 是第 $i$ 个智能体看到的局部信息。

## Page 248
### 公式与符号修复
- 完全合作时，页图中的共同目标函数是
  $$
  J(\theta^1, \cdots, \theta^m) = \mathbb{E}_S[V_\pi(S)].
  $$
- 非合作时，第 $i$ 个智能体的目标函数改为
  $$
  J^i(\theta^1, \cdots, \theta^m) = \mathbb{E}_S[V_\pi^i(S)].
  $$
- 本页明确给出每个智能体各自求解
  $$
  \max_{\theta^i} J^i(\theta^1, \cdots, \theta^m),
  \qquad i = 1, \cdots, m.
  $$
- 对应的梯度上升更新是
  $$
  \theta^i \leftarrow \theta^i + \alpha^i \cdot \nabla_{\theta^i} J^i(\theta^1, \cdots, \theta^m).
  $$
- 捕食者和猎物的例子写得很清楚：
  $$
  J^1 = -J^2.
  $$

### 图表在讲什么
- 本页无图，重点是把“共同优化一个目标”改成“每个人都在优化自己的目标，但目标又互相牵连”。

### 给总结 agent 的提醒
- 要专门解释：即使第 $i$ 个智能体只改自己的参数 $\theta^i$，它的目标函数仍然依赖其他人的策略参数。
- 这一页最适合用“你一动，我的游戏难度就变了”来解释非平稳性。

## Page 249
### 公式与符号修复
- 收敛判据不能用
  $$
  J^1 + J^2 + \cdots + J^m.
  $$
- 纳什均衡的定义框写的是：在其他智能体策略不变时，智能体 $i$ 单独改变 $\theta^i$，无法让
  $$
  J^i(\theta^1, \cdots, \theta^m)
  $$
  变大。
- 两种方法的策略记号是
  $$
  \pi(a \mid s, \theta_+^{\text{predator}}),\quad
  \pi(a \mid s, \theta_+^{\text{prey}}),
  $$
  $$
  \pi(a \mid s, \theta_-^{\text{predator}}),\quad
  \pi(a \mid s, \theta_-^{\text{prey}}).
  $$
- 页图里的示例平均回报是
  $$
  J_+^{\text{predator}} = 0.8,\quad J_+^{\text{prey}} = -0.8,
  $$
  $$
  J_-^{\text{predator}} = 0.1,\quad J_-^{\text{prey}} = -0.1.
  $$

### 图表在讲什么
- 本页没有插图，重点是两件事：
  - 非合作学习的“收敛”要看纳什均衡；
  - 非合作策略的“好坏”不能只看各自在训练配对中的平均回报。

### 给总结 agent 的提醒
- 一定要把“高回报可能只是碰上了弱对手”讲出来。
- 这里适合给读者引入 `cross-play` 的直觉，但不必强行用英文名。

## Page 250
### 公式与符号修复
- 评价两种方法时，要做交叉对决：
  $$
  \pi(a \mid s, \theta_+^{\text{predator}})
  \text{ 对决 }
  \pi(a \mid s, \theta_-^{\text{prey}}),
  $$
  $$
  \pi(a \mid s, \theta_-^{\text{predator}})
  \text{ 对决 }
  \pi(a \mid s, \theta_+^{\text{prey}}).
  $$
- 记录两方捕食者的平均回报，才能更公平地比较 $M_+$ 与 $M_-$。

### 图表在讲什么
- 本页基本是上一页“如何比较方法优劣”的收束：让一个方法训练出的捕食者去打另一个方法训练出的猎物。

### 给总结 agent 的提醒
- 总结里最好直接说“不要只看闭门训练分数，要看换对手后的表现”。

## Batch 2

## Page 251
### 公式与符号修复
- MAN-A2C 中，第 $i$ 个智能体对应
  $$
  \pi(a^i \mid s; \theta^i)
  \qquad \text{和} \qquad
  v(s; w^i).
  $$
- 页图把全局状态明确写成
  $$
  s = [o^1, \cdots, o^m].
  $$
- 非合作关系 MARL 的策略梯度定理写作
  $$
  \nabla_{\theta^i} J^i(\theta^1, \cdots, \theta^m)
  =
  \mathbb{E}_{S,A}
  \left[
  \left(Q_\pi^i(S, A) - b\right)\cdot
  \nabla_{\theta^i}\ln \pi(A^i \mid S; \theta^i)
  \right].
  $$
- 联合动作分布是各策略的乘积：
  $$
  \pi(A \mid S; \theta^1, \cdots, \theta^m)
  \triangleq
  \pi(A^1 \mid S; \theta^1)\times \cdots \times \pi(A^m \mid S; \theta^m).
  $$

### 图表在讲什么
- 本页没有流程图，重点是“每个智能体各有一个 critic，但 critic 仍要看全局状态”。

### 给总结 agent 的提醒
- 解释 actor-critic 角色分工时，要强调“评第 $i$ 个人，不等于只看第 $i$ 个人周围的信息”。
- 这一页和上一章最大的差别，是 critic 不再共享，而是每个智能体一份。

## Page 252
### 公式与符号修复
- 书上给出的近似策略梯度是
  $$
  \tilde g^i(s_t, a_t^i; \theta^i)
  \triangleq
  \left(
  r_t^i + \gamma \cdot v(s_{t+1}; w^i) - v(s_t; w^i)
  \right)
  \cdot
  \nabla_{\theta^i}\ln \pi(a_t^i \mid s_t; \theta^i).
  $$
- 策略网络更新写作
  $$
  \theta^i \leftarrow \theta^i + \beta \cdot \tilde g^i(s_t, a_t^i; \theta^i).
  $$
- TD 目标是
  $$
  \hat y_t^i = r_t^i + \gamma \cdot v(s_{t+1}; w^i).
  $$
- 训练步骤里使用目标网络 $v(s; w^{i-})$，并定义
  $$
  \hat y_t^i = r_t^i + \gamma \cdot \hat v_{t+1}^{i-},
  \qquad
  \delta_t^i = \hat v_t^i - \hat y_t^i.
  $$
- 价值网络、目标网络、策略网络更新分别是
  $$
  w_{\text{new}}^i
  \leftarrow
  w_{\text{now}}^i - \alpha \cdot \delta_t^i \cdot \nabla_{w^i} v(s_t; w_{\text{now}}^i),
  $$
  $$
  w_{\text{new}}^{i-}
  \leftarrow
  \tau \cdot w_{\text{new}}^i + (1-\tau)\cdot w_{\text{now}}^{i-},
  $$
  $$
  \theta_{\text{new}}^i
  \leftarrow
  \theta_{\text{now}}^i - \beta \cdot \delta_t^i \cdot \nabla_{\theta^i}\ln \pi(a_t^i \mid s_t; \theta_{\text{now}}^i).
  $$
- 页末明确写着：MAN-A2C 是同策略方法，不能使用经验回放。

### 图表在讲什么
- 本页无图，但实际上给出了一整套 MAN-A2C 的单步训练流程。

### 给总结 agent 的提醒
- 要提醒读者：这里出现负号，是因为书里把 TD 误差定义成“预测减目标”。
- 最好把“on-policy 所以不能回放旧经验”单独点出来。

## Page 253
### 公式与符号修复
- 决策阶段动作采样写作
  $$
  a_t^i \sim \pi(\cdot \mid s_t; \theta^i).
  $$
- 这里的全局状态仍是
  $$
  s_t = [o_t^1, \cdots, o_t^m].
  $$

### 图表在讲什么
- 本页没有图，作用是指出原始 MAN-A2C 在决策时依旧依赖全局状态，因此智能体并不能真正独立做决策。

### 给总结 agent 的提醒
- 这一页要作为三种架构的铺垫：工程问题不在于会不会更新，而在于部署时能不能拿到全局信息。

## Page 254
### 公式与符号修复
- 完全中心化实现中，中央控制器上部署
  $$
  v(s; w^1),\ v(s; w^2),\ \cdots,\ v(s; w^m),
  $$
  $$
  \pi(a^1 \mid s; \theta^1),\ \pi(a^2 \mid s; \theta^2),\ \cdots,\ \pi(a^m \mid s; \theta^m).
  $$
- 本页对比上一章 MAC-A2C 时，明确说出两点区别：
  - MAC-A2C 的中央控制器只有一个价值网络；
  - MAN-A2C 的每轮有各自的奖励 $r^i$，而不是单一团队奖励 $r$。

### 图表在讲什么
- 图 16.2 画的是“中心化训练 + 中心化决策”：中央控制器包办训练和出动作，智能体只负责和环境交互并回传观测、奖励。

### 给总结 agent 的提醒
- 这里一定要把“忠实实现算法，但不实用”讲出来。
- 可直接点明：这种方法适合讲清原理，不适合实时部署。

## Page 255
### 公式与符号修复
- 完全去中心化时，书上把原模型近似为
  $$
  \pi(a^i \mid s; \theta^i)
  \Longrightarrow
  \pi(a^i \mid o^i; \theta^i),
  $$
  $$
  v(s; w^i)
  \Longrightarrow
  v(o^i; w^i).
  $$
- “中心化训练 + 去中心化决策”只对策略网络做近似：
  $$
  \pi(a^i \mid s; \theta^i)
  \Longrightarrow
  \pi(a^i \mid o^i; \theta^i),
  \qquad
  \forall i = 1, \cdots, m.
  $$
- 此时中央控制器上保留的是
  $$
  v(s; w^1),\ \cdots,\ v(s; w^m),
  \qquad
  v(s; w^{1-}),\ \cdots,\ v(s; w^{m-}).
  $$

### 图表在讲什么
- 图 16.3 画的是完全去中心化，也叫 `independent actor-critic`。
- 本页文字已经明确评价：这种方法本质上更像单智能体强化学习，而不是严格的多智能体强化学习。

### 给总结 agent 的提醒
- 对完全去中心化，不要只写“更快”，还要写“它忽略了别人也在学习这件事”。
- 对 CTDE，要突出“只把 actor 改成看本地观测，critic 仍保留全局信息”。

## Page 256
### 公式与符号修复
- CTDE 的动作采样是
  $$
  a_t^i \sim \pi(\cdot \mid o_t^i; \theta_{\text{now}}^i),
  \qquad
  \forall i = 1, \cdots, m.
  $$
- 中央控制器把局部观测拼成
  $$
  s_t = [o_t^1, \cdots, o_t^m],
  \qquad
  s_{t+1} = [o_{t+1}^1, \cdots, o_{t+1}^m].
  $$
- 价值预测、目标网络预测与 TD 量分别是
  $$
  \hat v_t^i = v(s_t; w_{\text{now}}^i),
  \qquad
  \hat v_{t+1}^{i-} = v(s_{t+1}; w_{\text{now}}^{i-}),
  $$
  $$
  \hat y_t^i = r_t^i + \gamma \cdot \hat v_{t+1}^{i-},
  \qquad
  \delta_t^i = \hat v_t^i - \hat y_t^i.
  $$

### 图表在讲什么
- 图 16.4 是 CTDE 的训练结构：中央控制器上有所有价值网络，智能体本地只保留策略网络；控制器把每个智能体对应的 TD 误差 $\delta^i$ 反馈回去。

### 给总结 agent 的提醒
- 这张图最适合解释成“训练时中央控制器像教练，算分后把反馈发给球员”。

## Page 257
### 公式与符号修复
- CTDE 中后半段更新写作
  $$
  w_{\text{new}}^i
  \leftarrow
  w_{\text{now}}^i - \alpha \cdot \delta_t^i \cdot \nabla_{w^i} v(s_t; w_{\text{now}}^i),
  $$
  $$
  w_{\text{new}}^{i-}
  \leftarrow
  \tau \cdot w_{\text{new}}^i + (1-\tau)\cdot w_{\text{now}}^{i-},
  $$
  $$
  \theta_{\text{new}}^i
  \leftarrow
  \theta_{\text{now}}^i - \beta \cdot \delta_t^i \cdot \nabla_{\theta^i}\ln \pi(a_t^i \mid o_t^i; \theta_{\text{now}}^i).
  $$
- 决策阶段仅保留
  $$
  \pi(a^i \mid o^i; \theta^i).
  $$

### 图表在讲什么
- 本页没有新图，但把 CTDE 的训练收尾和去中心化决策讲完整了。

### 给总结 agent 的提醒
- 结论要写直白：训练期需要通信，部署期不需要通信，所以这种架构通常最实用。

## Batch 3

## Page 258
### 公式与符号修复
- MADDPG 对第 $i$ 个智能体使用
  $$
  \mu(o^i; \theta^i)
  \qquad \text{和} \qquad
  q(s, a; w^i).
  $$
- 页图里价值网络输入的是
  $$
  s = [o^1, \cdots, o^m],
  \qquad
  a = [a^1, \cdots, a^m].
  $$
- 动作是确定性的：
  $$
  a^i = \mu(o^i; \theta^i).
  $$

### 图表在讲什么
- 图 16.5 画的是“所有智能体的 actor + 第 $i$ 个智能体的 critic”：第 $i$ 个 critic 评价的是“所有人一起做出动作后的局面”，但评分服务于改进第 $i$ 个 actor。

### 给总结 agent 的提醒
- 一定要向初学者解释：critic 看全局，不是因为它替所有人打总分，而是因为想评价“我的动作好不好”，往往必须知道别人也做了什么。

## Page 259
### 公式与符号修复
- MADDPG 是异策略方法，可以使用经验回放；一条经验写作
  $$
  (s_t, a_t, r_t, s_{t+1}),
  $$
  其中
  $$
  s_t = [o_t^1, \cdots, o_t^m],
  \quad
  a_t = [a_t^1, \cdots, a_t^m],
  $$
  $$
  s_{t+1} = [o_{t+1}^1, \cdots, o_{t+1}^m],
  \quad
  r_t = [r_t^1, \cdots, r_t^m].
  $$
- 第 $i$ 个 actor 的目标函数是
  $$
  \hat J^i(\theta^1, \cdots, \theta^m)
  =
  \mathbb{E}_S
  \left[
  q\left(
  S,
  [\mu(O^1; \theta^1), \cdots, \mu(O^m; \theta^m)];
  w^i
  \right)
  \right].
  $$
- 蒙特卡洛近似后，链式法则给出的梯度是
  $$
  g_\theta^i
  =
  \nabla_{\theta^i}\mu(o_t^i; \theta^i)
  \cdot
  \nabla_{\hat a_t^i} q(s_t, [\hat a_t^1, \cdots, \hat a_t^m]; w^i).
  $$
- 策略更新是
  $$
  \theta^i \leftarrow \theta^i + \beta \cdot g_\theta^i.
  $$

### 图表在讲什么
- 本页无图，重点是“连续动作下不用采样分布求 log 概率了，而是直接让 critic 对动作求导，再把梯度传回 actor”。

### 给总结 agent 的提醒
- 这里不要把确定策略梯度讲得太抽象，可以直接说成“先看 critic 喜欢哪个方向的动作，再把 actor 往那个方向推一点”。

## Page 260
### 公式与符号修复
- 用所有 actor 在下一时刻观测上计算动作：
  $$
  \hat a_{t+1}^1 = \mu(o_{t+1}^1; \theta^1),
  \quad \cdots \quad
  \hat a_{t+1}^m = \mu(o_{t+1}^m; \theta^m).
  $$
- 记
  $$
  \hat a_{t+1} = [\hat a_{t+1}^1, \cdots, \hat a_{t+1}^m].
  $$
- 第 $i$ 个 critic 的 TD 目标与 TD 误差是
  $$
  \hat y_t^i = r_t^i + \gamma \cdot q(s_{t+1}, \hat a_{t+1}; w^i),
  $$
  $$
  \delta_t^i = q(s_t, a_t; w^i) - \hat y_t^i.
  $$
- critic 更新是
  $$
  w^i \leftarrow w^i - \alpha \cdot \delta_t^i \cdot \nabla_{w^i} q(s_t, a_t; w^i).
  $$

### 图表在讲什么
- 图 16.6 画的是 MADDPG 的中心化训练：中央控制器保存所有 actor、critic 和经验回放数组。

### 给总结 agent 的提醒
- 这页最该强调的是“回放里存的是所有人的联合经验”，所以单个智能体没法自己完成这套训练。

## Page 261
### 公式与符号修复
- 本页明确解释为什么 MADDPG 必须中心化训练：训练第 $i$ 个 actor/critic 需要经验回放中的一条联合记录、所有 actor，以及第 $i$ 个 critic。
- 行为策略示例写作
  $$
  a^i = \mu(o^i; \theta_{\text{old}}^i) + \epsilon,
  $$
  其中 $\epsilon$ 是与动作同维度的随机噪声。
- 训练时中央控制器还需要每个智能体各自的目标策略网络和目标价值网络。
- 抽取一条经验后，页图给出的前四步是：
  - 目标 actor 预测 $\hat a_{t+1}^{i-}$；
  - 目标 critic 预测 $\hat q_{t+1}^{i-}$；
  - 计算 TD 目标 $\hat y_t^i$；
  - 当前 critic 预测 $\hat q_t^i$。

### 图表在讲什么
- 本页没有新图，重点是把“收集经验”和“更新网络”拆开：收集时可以加噪声探索，训练时则在中央控制器上统一抽样更新。

### 给总结 agent 的提醒
- 对行为策略要说清楚：它可以和目标策略不同，这正是 off-policy 能回放旧经验的原因。

## Page 262
### 公式与符号修复
- 中央控制器后半段更新流程是
  $$
  \delta_t^i = \hat q_t^i - \hat y_t^i,
  $$
  $$
  w_{\text{new}}^i
  \leftarrow
  w_{\text{now}}^i - \alpha \cdot \delta_t^i \cdot \nabla_{w^i} q(s_t, a_t; w_{\text{now}}^i),
  $$
  $$
  \hat a_t^i = \mu(o_t^i; \theta_{\text{now}}^i),
  $$
  $$
  \theta_{\text{new}}^i
  \leftarrow
  \theta_{\text{now}}^i
  -
  \beta \cdot
  \nabla_{\theta^i}\mu(o_t^i; \theta_{\text{now}}^i)
  \cdot
  \nabla_{a_t^i} q(s_t, \hat a_t; w_{\text{now}}^i),
  $$
  $$
  \theta_{\text{new}}^{i-}
  \leftarrow
  \tau \cdot \theta_{\text{new}}^i + (1-\tau)\cdot \theta_{\text{now}}^{i-},
  $$
  $$
  w_{\text{new}}^{i-}
  \leftarrow
  \tau \cdot w_{\text{new}}^i + (1-\tau)\cdot w_{\text{now}}^{i-}.
  $$
- 本页给出的三个改进方向是：
  - 用 TD3 的三种技巧改进；
  - 在 actor/critic 中加入 RNN 记忆历史观测；
  - 在 critic 中使用注意力机制。
- 去中心化决策时，动作就是
  $$
  a^i = \mu(o^i; \theta^i).
  $$

### 图表在讲什么
- 图 16.7 画的是训练完成后的部署结构：每个智能体本地只保留自己的确定性策略网络。

### 给总结 agent 的提醒
- MADDPG 的主线结论要写成一句话：训练要集中，执行可以本地化。
- `\hat a_t` 和回放里原始的 $a_t$ 不是一回事，这一点可提醒但不必写太细。

## Page 263
### 公式与符号修复
- 知识点页可压成四句：
  - 非合作下，各智能体有不同奖励、回报、价值函数、目标函数；
  - 收敛更适合用纳什均衡描述；
  - 非合作场景里最常用架构仍然是 CTDE；
  - MADDPG 是连续控制场景下的重要代表方法。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 收尾时基本可以围绕这四句组织。

## Page 264
### 公式与符号修复
- 文献页明确说：MAN-A2C 是本书为了教学而设计的名字，不是论文里的既有算法名。
- MADDPG 来自 Lowe 等人 2017 年论文；改进版本叫 MATD3。

### 图表在讲什么
- 无图。

### 给总结 agent 的提醒
- 正文里不需要展开文献，但最好顺手说明“MAN-A2C 更像教学桥梁，MADDPG 才是常见代表方法”。
