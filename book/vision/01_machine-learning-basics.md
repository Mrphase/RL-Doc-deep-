# 1 机器学习基础 视觉补强

- 来源章节：`book/chapters/01_machine-learning-basics.md`
- 页图目录：`book/page-images/01_machine-learning-basics`

## Batch 1

## Page 11
### 公式与符号修复
- `x = [x_1, x_2, \dots, x_d]^T`，其中 `x \in \mathbb{R}^d`，`x` 是列向量。
- `f(x;w,b) \triangleq x^T w + b`
- 展开式：`f(x;w,b) \triangleq w_1x_1 + w_2x_2 + \cdots + w_dx_d + b`
- 训练后预测：`f(x;\hat w,\hat b) \triangleq x^T \hat w + \hat b`
- 最小二乘损失：`L(w,b) = \frac{1}{2n}\sum_{i=1}^n [f(x_i;w,b)-y_i]^2`
- 最优解应写成：`(\hat w,\hat b) = \arg\min_{w,b}\frac{1}{2n}\sum_{i=1}^n [f(x_i;w,b)-y_i]^2`
- 正则化目标：`\min_{w,b} L(w,b) + \lambda R(w)`
- 常见正则项：`R(w)=\|w\|_2^2` 和 `R(w)=\|w\|_1`

### 图表在讲什么
- 本页没有图或表，主要在讲线性回归怎么把房屋属性映射到一个价格预测。

### 给总结 agent 的提醒
- 这一页的核心是“特征向量 `x` -> 线性打分 -> 标量预测”。
- `w` 是权重，`b` 是偏置；`b` 不依赖具体特征。
- `\lambda` 是正则化系数，通常用验证集和交叉验证来选。

## Page 12
### 公式与符号修复
- 新样本预测：`\hat y' = f(x';\hat w,\hat b)`，这里 `x'` 表示待预测的房屋特征。
- 单个样本的预测：`\hat y_i = f(x_i;\hat w,\hat b)`
- 最小二乘损失：`L(w,b) = \frac{1}{2n}\sum_{i=1}^n [f(x_i;w,b)-y_i]^2`
- 最优解应是：`(\hat w,\hat b) = \arg\min_{w,b}\frac{1}{2n}\sum_{i=1}^n [f(x_i;w,b)-y_i]^2`
- 预测公式：`\hat y = x^T \hat w + \hat b`
- 正则化目标：`\min_{w,b} L(w,b) + \lambda R(w)`
- 常见正则项：`R(w)=\|w\|_2^2` 和 `R(w)=\|w\|_1`

### 图表在讲什么
- 本页没有图或表，重点是把线性回归拆成四步：准备数据、定义损失、求解参数、做预测。

### 给总结 agent 的提醒
- 这里最容易漏的是 `arg\min`，OCR 常把它吃掉。
- 这页强调监督学习流程，不是新模型。
- 数据集被分成训练集、验证集、测试集，后面调正则强度会用验证集。

## Page 13
### 公式与符号修复
- 二元分类里，标签 `y \in \{0,1\}`。
- 特征向量：`x = [x_1, x_2, \dots, x_d]^T`
- 线性 sigmoid 分类器：`f(x;w,b) \triangleq \operatorname{sigmoid}(x^T w + b)`
- Sigmoid 函数：`\operatorname{sigmoid}(z) \triangleq \frac{1}{1+\exp(-z)}`
- 概率向量写作：`p=[p_1,\dots,p_m]^T`，`q=[q_1,\dots,q_m]^T`
- 分布约束：`p_j \ge 0`，`q_j \ge 0`，`\sum_{j=1}^m p_j = 1`，`\sum_{j=1}^m q_j = 1`

### 图表在讲什么
- 图 1.1 是“线性二元分类器”：先算 `z = x^T w + b`，再把 `z` 送进 sigmoid。
- 图里的节点依次是“向量 `x`”、“线性函数（参数 `w,b`）”、“中间分数 `z`”、“Sigmoid 激活函数”、“输出 `\hat y = \operatorname{sigmoid}(z)`”。
- 这个结构的意思很直接：先把输入压成一个分数，再把分数压到 `0~1`，当成阳性概率。

### 给总结 agent 的提醒
- 这里从回归切到二元分类，输出不再是房价，而是“是阳性”的概率。
- `\hat y` 不是硬标签，而是概率型输出。
- 这页是在为交叉熵做铺垫，先定义一般的离散概率分布 `p` 和 `q`。

## Page 14
### 公式与符号修复
- 图 1.2 画的是 sigmoid 曲线，横轴是输入 `z`，纵轴在 `0` 到 `1` 之间。
- 交叉熵：`H(p,q) = -\sum_{j=1}^{m} p_j \ln q_j`
- 熵：`H(p) = H(p,p) = -\sum_{j=1}^{m} p_j \ln p_j`
- KL 散度：`KL(p,q) = \sum_{j=1}^{m} p_j \ln \frac{p_j}{q_j}`
- 关系式：`KL(p,q) = H(p,q) - H(p)`
- 零概率项按常见约定取 `0`，例如 `0\ln\frac{0}{q}=0`
- 二元标签向量和预测向量分别写成：
$$
\begin{bmatrix}
y_i \\
1-y_i
\end{bmatrix}
\qquad
\begin{bmatrix}
f(x_i;w,b) \\
1-f(x_i;w,b)
\end{bmatrix}
$$

### 图表在讲什么
- 图 1.2 展示的是 sigmoid 的 S 形曲线。
- 它的直观含义是：输入很小时输出接近 `0`，输入很大时输出接近 `1`，中间平滑过渡。
- 这就是为什么它适合把线性分数变成概率。

### 给总结 agent 的提醒
- 这页的重点是“交叉熵”和“KL 散度”的关系：固定真实分布 `p` 时，最小化 KL 等价于最小化交叉熵。
- 作者把二元分类的标签和预测都改写成 2 维概率向量，方便直接套交叉熵。
- 这一页最后开始进入分类损失的定义，完整的平均损失公式在下一页才写完。

## Batch 2

下面按页补强，优先修公式、符号和图注。

## Page 15
### 公式与符号修复
- 上半页是逻辑斯蒂回归的二分类交叉熵，建议写成：
  \[
  L(w,b)=\frac{1}{n}\sum_{i=1}^{n}
  H\!\left(
  \begin{bmatrix}
  y_i\\
  1-y_i
  \end{bmatrix},
  \begin{bmatrix}
  f(x_i;w,b)\\
  1-f(x_i;w,b)
  \end{bmatrix}
  \right)
  \]
- 正则化目标应写成：
  \[
  \min_{w,b}\; L(w,b)+\lambda R(w)
  \]
  这里 `R(w)` 常见是 \(\|w\|_2^2\) 或 \(\|w\|_1\)。
- 这一页开始切到 softmax，多分类标签要做 one-hot 编码，`0` 到 `9` 映射成 10 维向量：
  \[
  0\mapsto [1,0,0,0,0,0,0,0,0,0]^T,\quad
  \ldots,\quad
  9\mapsto [0,0,0,0,0,0,0,0,0,1]^T
  \]
- 记号要保留清楚：\(y_1,\ldots,y_n \in \{0,1\}^{10}\)，\(x_1,\ldots,x_n \in \mathbb{R}^{784}\)，这里 \(784=28\times 28\)。
- `softmax` 的定义建议写成：
  \[
  \mathrm{softmax}(z)\triangleq
  \frac{1}{\sum_{l=1}^{k}\exp(z_l)}
  [\exp(z_1),\exp(z_2),\ldots,\exp(z_k)]^T
  \]
  输入和输出都是 \(k\) 维向量，输出是概率向量。

### 图表在讲什么
- 图 1.3 是 MNIST 手写数字样本墙，展示了 0 到 9 的多种手写写法，意思是同一个数字也会有很多笔迹变化。

### 给总结 agent 的提醒
- 这页是“逻辑斯蒂回归收尾 + softmax 开头”的过渡页，二分类的标量标签和多分类的 one-hot 标签不要混。
- 这里的 `f(x;w,b)` 表示二分类里“是正类”的概率，`softmax` 则是把一组分数变成整套类别概率。

## Page 16
### 公式与符号修复
- 图里和正文都在对比 `softmax` 与 `max`，核心意思是：`softmax` 会把分数变成概率分布，`max` 只是把最大值挑出来。
- 线性 softmax 分类器要写成：
  \[
  \pi=\mathrm{softmax}(z),\qquad z=Wx+b
  \]
  其中 \(W\in\mathbb{R}^{k\times d}\)，\(b\in\mathbb{R}^{k}\)。
- 为避免参数不唯一，书里加了零和约束：
  \[
  \sum_{j=1}^{k} w_j=\mathbf 0,\qquad \sum_{j=1}^{k} b_j=0
  \]
  这里 \(w_j\) 是矩阵 \(W\) 的第 \(j\) 行，\(b_j\) 是向量 \(b\) 的第 \(j\) 个元素，\(\mathbf 0\) 是全零向量。
- 示例输出向量要保留成：
  \[
  \pi=
  [0.1,0.6,0.02,0.01,0.01,0.2,0.01,0.03,0.01,0.01]^T
  \]
  这表示 10 个类别的概率分布。

### 图表在讲什么
- 图 1.4 的意思是，`softmax` 会把左边那组 10 个实数变成右边 10 个概率，最大的分量会被放大，但小分量不会直接变成 0。
- 图 1.5 的意思是，`max` 只保留最大那个位置，其余全部变成 0，所以输出像 one-hot。
- 两张图合起来是在强调：`softmax` 是“软”的，`max` 是“硬”的。

### 给总结 agent 的提醒
- 这个例子里类别编号是 0 到 9，`π` 的最大分量在第 1 个位置，所以模型判成数字 `1`。
- 记住 `π_j` 表示“属于第 `j` 类的概率”，不是一个普通分数。

## Page 17
### 公式与符号修复
- 线性 softmax 分类器的结构图要对应成：
  \[
  \pi=\mathrm{softmax}(z),\qquad z=Wx+b
  \]
  图中的箭头是 `x -> z -> π`，其中 `π` 是输出概率向量。
- 训练时对第 \(i\) 张图像，预测写成：
  \[
  \pi_i=\mathrm{softmax}(Wx_i+b)
  \]
- 损失函数是平均交叉熵，也就是负对数似然：
  \[
  L(W,b)=\frac{1}{n}\sum_{i=1}^{n} H(y_i,\pi_i)
  \]
- 优化问题要写成：
  \[
  \min_{W,b}\; L(W,b)+\lambda R(W)
  \]
  最终求的是最优解 \((\hat W,\hat b)\)。
- 这里的 `y_i` 是 10 维 one-hot 标签，`x_i` 是展平后的输入向量。

### 图表在讲什么
- 图 1.6 就是“线性层 + softmax 层”的流程图。
- 左边绿色条是输入 `x`，中间红色条是线性变换后的 `z=Wx+b`，右边紫色条是 softmax 后的 `π`。
- 这图想表达的是：先算每个类别的打分，再把打分变成概率。

### 给总结 agent 的提醒
- 这页最关键的是“预测是概率向量，损失是交叉熵均值，优化时加正则项”。
- 正则项在这里写成 `R(W)`，重点是惩罚权重，不是偏置。
- 训练步骤里通常会随机或全零初始化，再用梯度下降、随机梯度下降等方法更新参数。

## Page 18
### 公式与符号修复
- 全连接层要写成：
  \[
  x'=\sigma(z),\qquad z=Wx+b
  \]
  其中 \(W\in\mathbb{R}^{d'\times d}\)，\(b\in\mathbb{R}^{d'}\)。
- `σ(·)` 是激活函数，正文里提到 softmax、sigmoid、ReLU 都可以用，具体取决于任务。
- `ReLU` 的定义要修成：
  \[
  \mathrm{ReLU}(z)=
  [(z_1)_+,(z_2)_+,\ldots,(z_{d'})_+]^T,\qquad
  (z_i)_+=\max\{z_i,0\}
  \]
- 多层感知器的前两层应写成：
  \[
  x^{(1)}=\sigma_1\!\left(W^{(1)}x^{(0)}+b^{(1)}\right),\qquad
  x^{(2)}=\sigma_2\!\left(W^{(2)}x^{(1)}+b^{(2)}\right)
  \]
  这一页只展开到前两层，后面层的写法是同样的模式。

### 图表在讲什么
- 图 1.7 画的是一个全连接层，结构是 `x -> 线性函数 -> z -> 激活函数 -> x'`。
- 图里把激活函数示意成 `Sigmoid`，只是举例，不代表全连接层只能接 sigmoid。
- 这张图想表达的核心是：一个全连接层本质上就是“线性变换 + 激活函数”。

### 给总结 agent 的提醒
- 这里开始从线性分类器过渡到神经网络，重点是“层叠多个全连接层就成了 MLP”。
- 不同层的参数是不同的，写法要保留成 \(W^{(l)}\)、\(b^{(l)}\)、\(\sigma_l\) 这种层级记号。
- 隐层常用 `ReLU`，输出层用什么激活要看任务，二分类常用 `sigmoid`，多分类常用 `softmax`，回归可以不用激活。

## Batch 3

## Page 19
### 公式与符号修复
- 这一页的核心层公式应写成：
  \[
  x^{(\ell)}=\sigma_\ell\!\left(W^{(\ell)}x^{(\ell-1)}+b^{(\ell)}\right)
  \]
- OCR 里那些 `?`、`x(?)`、`W(?)`，这里都应统一修成 `\ell` 相关的层号。
- 参数符号是 `W^{(1)},\dots,W^{(\ell)}` 和 `b^{(1)},\dots,b^{(\ell)}`，表示每一层都有自己的参数。

### 图表在讲什么
- 图 1.8 画的是一个 3 层全连接网络 / MLP。
- 节点标签依次是 `x^{(0)} \to x^{(1)} \to x^{(2)} \to x^{(3)}`。
- 每个蓝色块里都标了本层参数，比如 `W^{(1)}, b^{(1)}`、`W^{(2)}, b^{(2)}`、`W^{(3)}, b^{(3)}`。
- 这图想表达的是：输入向量经过一层层“线性变换 + 激活函数”后，得到最终输出。

### 给总结 agent 的提醒
- 这页的重点是“把单层全连接层堆起来”，形成多层感知器。
- 隐层宽度和激活函数是超参数；输出层宽度由任务决定，比如二分类常用 `1`，MNIST 多分类用 `10`。
- 隐层通常用 `ReLU`，输出层按任务选 `sigmoid`、`softmax`，回归可不加激活函数。

## Page 20
### 公式与符号修复
- 这一页几乎没有新推导公式，重点是图里的符号：
  `X^{(0)}`, `X^{(1)}`, `X^{(2)}`, `X`, `\pi`。
- `X^{(0)}` 表示输入张量，`X^{(1)}`、`X^{(2)}` 是中间特征张量。
- 图 1.10 里的 `\pi` 是最终输出的 10 维概率向量。
- 图 1.9 里的 `向量化` 就是把最后一个张量拉平成特征向量。

### 图表在讲什么
- 图 1.9 表达的是 CNN 的特征提取流程：输入张量 `X^{(0)}` 经过卷积层，变成 `X^{(1)}`、`X^{(2)}`，最后向量化成特征向量。
- 图里的意思不是卷积细节，而是“卷积层负责逐层抽特征，末尾把特征整理成向量”。
- 图 1.10 表达的是 MNIST 分类流程：图片 `X` 先过 `卷积网络`，得到 `特征向量`，再过 `全连接网络`，最后通过 `Softmax 激活函数` 输出 `\pi`。
- `\pi` 的 10 个元素对应数字 `0` 到 `9` 的类别概率。

### 给总结 agent 的提醒
- 这页要牢牢记住：CNN 是特征提取器，后面的全连接网络是分类头。
- 输入可以是矩阵或三阶张量，输出先变成特征向量，再变成类别概率。
- 读图时要分清 `X`、`X^{(i)}` 和 `\pi`，它们分别是输入、卷积中间特征和最终预测。

## Page 21
### 公式与符号修复
- 优化问题写成：
  \[
  \min_{w^{(1)},\dots,w^{(\ell)}} L\!\left(w^{(1)},\dots,w^{(\ell)}\right)
  \]
- 梯度记号应为：
  \[
  \nabla_{w^{(i)}}L\!\left(w^{(1)},\dots,w^{(\ell)}\right)
  \triangleq
  \frac{\partial L\!\left(w^{(1)},\dots,w^{(\ell)}\right)}{\partial w^{(i)}}
  \]
- GD 更新式应为：
  \[
  w^{(i)}_{\mathrm{new}}
  \leftarrow
  w^{(i)}_{\mathrm{now}}
  - \alpha \,\nabla_{w^{(i)}}L\!\left(w^{(1)}_{\mathrm{now}},\dots,w^{(\ell)}_{\mathrm{now}}\right)
  \]
- SGD 的连加形式应为：
  \[
  L\!\left(w^{(1)},\dots,w^{(\ell)}\right)
  =
  \frac1n\sum_{j=1}^{n}F_j\!\left(w^{(1)},\dots,w^{(\ell)}\right)
  \]
- SGD 更新式应为：
  \[
  w^{(i)}_{\mathrm{new}}
  \leftarrow
  w^{(i)}_{\mathrm{now}}
  - \alpha \,\nabla_{w^{(i)}}F_j\!\left(w^{(1)}_{\mathrm{now}},\dots,w^{(\ell)}_{\mathrm{now}}\right)
  \]

### 图表在讲什么
- 这一页没有新图，主要是在对比 GD 和 SGD 的更新方式。
- GD 用全部样本算梯度，SGD 每次只抽一个样本项 `j` 来近似更新。

### 给总结 agent 的提醒
- `w^{(i)}` 可以是向量、矩阵或张量，`∇_{w^{(i)}}L` 的形状必须和它完全一致。
- `\alpha` 是学习率 / 步长，太大太小都会影响收敛。
- 这里最关键的直觉是：GD 是全量更新，SGD 是随机近似更新，深度学习里更常用 SGD 或其变体。

## Page 22
### 公式与符号修复
- 这一页先补了训练里常见的实际结论：通常用 `SGD` 及其变体，不用纯 `GD`。
- 常见变体名要保留完整：`SGD+Momentum`、`AdaGrad`、`Adam`、`RMSProp`。
- 反向传播部分先把偏置 `b` 省略，网络写成：
  \[
  x^{(1)}=\sigma_1\!\left(W^{(1)}x^{(0)}\right),\quad
  x^{(2)}=\sigma_2\!\left(W^{(2)}x^{(1)}\right),\quad
  \dots,\quad
  x^{(\ell)}=\sigma_\ell\!\left(W^{(\ell)}x^{(\ell-1)}\right)
  \]
- 损失写成：
  \[
  z=H\!\left(y,x^{(\ell)}\right)
  \]
  其中 `H` 是交叉熵，`y` 是真实标签，`z` 是标量损失。
- 需要求的梯度是：
  \[
  \frac{\partial z}{\partial W^{(1)}},\frac{\partial z}{\partial W^{(2)}},\dots,\frac{\partial z}{\partial W^{(\ell)}}
  \]
- 单变量链式法则写成：
  \[
  h=g\circ f,\quad h(x)=g(f(x)),\quad h'(x)=g'(f(x))f'(x)
  \]
- 页底开始引入多变量版本：
  \[
  f:\mathbb{R}^d\to\mathbb{R}^m
  \]

### 图表在讲什么
- 图 1.11 画的是变量的依赖关系，也就是计算图。
- 红色的 `x^{(0)} \to x^{(1)} \to x^{(2)} \to \cdots \to x^{(\ell)} \to z` 表示前向传播链。
- 下方的 `W^{(1)}`, `W^{(2)}`, `W^{(\ell-2)}`, `W^{(\ell-1)}`, `W^{(\ell)}` 表示每层参数连到对应层输出。
- 这张图的作用是告诉你：反向传播时，梯度要沿着这条依赖链往回传。

### 给总结 agent 的提醒
- 这页的核心是“反向传播 = 链式法则在计算图上的应用”。
- 先从输出层的损失梯度开始，再一层层往前传。
- 这里先忽略 `b` 只是为了讲清楚原理，不代表实际实现里不需要偏置。
- 这一页还在强调一个实用结论：非凸深度网络里，`SGD` / mini-batch SGD 及其变体通常比纯 `GD` 更合适，因为它们更容易跳出鞍点，而且单步代价更低。

## Batch 4

## Page 23
### 公式与符号修复
- \(g:\mathbb{R}^m\to\mathbb{R}^p\)，\(h=g\circ f:\mathbb{R}^d\to\mathbb{R}^p\)。
- \(f=[f_1,\dots,f_m]^T\)。按本书记法，\(\frac{\partial f}{\partial x}\) 是一个 \(d\times m\) 的 Jacobian，其中 \((i,j)\) 元素是 \(\frac{\partial f_j}{\partial x_i}\)。
- 链式法则写成：
  \[
  \frac{\partial h}{\partial x}
  =
  \frac{\partial f}{\partial x}\cdot \frac{\partial g}{\partial f}
  \]
- 反向传播循环应修正为先求 \(\frac{\partial z}{\partial x^{(l)}}\)，再从 \(i=l,\dots,1\) 依次计算：
  \[
  \frac{\partial z}{\partial W^{(i)}}=
  \frac{\partial x^{(i)}}{\partial W^{(i)}}\cdot \frac{\partial z}{\partial x^{(i)}},
  \qquad
  \frac{\partial z}{\partial x^{(i-1)}}=
  \frac{\partial x^{(i)}}{\partial x^{(i-1)}}\cdot \frac{\partial z}{\partial x^{(i)}}
  \]
- 如果 \(x\) 是矩阵或张量，要先展平成列向量，比如 \(d_1\times d_2\times d_3\) 张量先变成 \(d_1d_2d_3\) 维向量，再套链式法则。

### 图表在讲什么
- 图 1.12 画的是反向传播路径：从右侧损失 \(z\) 开始，梯度沿着 \(x^{(l)} \leftarrow x^{(l-1)} \leftarrow \cdots \leftarrow x^{(0)}\) 往左传。
- 每个中间层 \(x^{(i)}\) 下面对应一个参数 \(W^{(i)}\)，表示回传时既要算当前层参数梯度，也要把梯度继续传给前一层。
- 最左边的 \(x^{(0)}\) 是输入层，没有单独的 \(W^{(0)}\)。

### 给总结 agent 的提醒
- 这里的 \(z\) 是损失标量，不要和后面 softmax 题里的输出向量 \(z\) 混淆。
- 本书的 Jacobian 记法是“输入维在前、输出维在后”，所以链式法则看起来是左乘。

## Page 24
### 公式与符号修复
- 本页没有新公式；需要保留的关键词是 `sigmoid`、`softmax`、`ReLU`、`MLP`、`Conv2D`、`CNN`、`RMSProp`、`ADAM`、`TensorFlow`、`PyTorch`。
- 术语对应关系要记准：线性回归 = 线性输出，逻辑斯蒂回归 = `sigmoid`，softmax 分类器 = `softmax`。

### 图表在讲什么
- 本页没有图表，是“知识点”总结页。

### 给总结 agent 的提醒
- 这一页是在收束前面内容：线性模型、全连接网络（`MLP`）、卷积网络（`CNN`）、梯度下降及其变体、反向传播。
- 重点不是推公式，而是把“模型类型 -> 输出层/激活函数 -> 训练方法”这条线记住。

## Page 25
### 公式与符号修复
- 第 4 题里的全连接层公式应为 \(z=Wx+b\)，其中 \(W\in\mathbb{R}^{d_{\text{out}}\times d_{\text{in}}}\)，\(b\in\mathbb{R}^{d_{\text{out}}\times 1}\)，参数量是 \(d_{\text{out}}d_{\text{in}}+d_{\text{out}}\)。
- 第 5 题里的 softmax 定义应为：
  \[
  z_i=\frac{\exp(x_i)}{\sum_{j=1}^d \exp(x_j)}
  \]
- 题目给定 \(x=[-20,-10,0,10,20]\)，所以 \(\mathrm{softmax}(x)\) 的输出 \(z\) 满足 \(z_i\ge 0\)、\(\sum_i z_i=1\)，因此 \(\sum_{i=1}^5 |z_i|=1\)。

### 图表在讲什么
- 本页没有图，主要是习题。

### 给总结 agent 的提醒
- 题 1-3 在考输出层选择：回归、二分类、多分类分别对应不同的输出激活思路。
- 题 4 的核心是“参数量最大的全连接层更该优先正则化”；在这组数字里是第二层。
- 题 5 的空白答案是 `1`。

## Page 26
### 公式与符号修复
- 本页没有正文、公式或符号需要修复。

### 图表在讲什么
- 本页没有图表，只有页眉和页码。

### 给总结 agent 的提醒
- 这是空白过渡页，可以直接忽略。
