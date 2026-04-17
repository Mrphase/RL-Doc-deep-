# 渲染冒烟样例

这份样例同时覆盖中文、行内公式、块公式、表格和 Mermaid 流程图。

行内公式：$Q(s, a) = r + \gamma \max_{a'} Q(s', a')$。

$$
J(\theta)=\mathbb{E}_{\tau \sim \pi_\theta}\left[\sum_{t=0}^{T-1}\gamma^t r_t\right]
$$

| 项目 | 含义 |
| --- | --- |
| 状态 | 环境在某一时刻的描述 |
| 动作 | 智能体做出的选择 |

```mermaid
flowchart TD
  A[观察状态 s] --> B[按策略选择动作 a]
  B --> C[环境返回奖励 r 和新状态 s']
  C --> D[更新价值或策略]
```
