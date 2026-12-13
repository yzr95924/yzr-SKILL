# 排队模型笔记

## 基本符号

- `λ`：平均到达率
- `μ`：单个服务台的平均服务率
- `L`：系统中的平均请求数
- `W`：请求在系统中的平均停留时间
- `ρ`：服务台利用率

## 常用公式

Little 定律：

$L = \lambda W$

单服务台利用率：

$\rho = \frac{\lambda}{\mu}$

平均队列长度：

$L_q = \frac{\rho^2}{1-\rho}$

平均等待时间：

$W_q = \frac{\lambda}{\mu(\mu-\lambda)}$

勾股定理：

$\sqrt{a^2+b^2}$

## 多服务台模型

当系统有 `c` 个服务台时，空闲概率为：

$P_0 = \left[\sum_{n=0}^{c-1}\frac{(\lambda/\mu)^n}{n!}+\frac{(\lambda/\mu)^c}{c!}\left(1-\frac{\lambda}{c\mu}\right)^{-1}\right]^{-1}$

平均排队长度为：

$L_q = \frac{P_0(\lambda/\mu)^c\rho}{c!(1-\rho)^2}$

这些公式只在到达过程近似泊松、服务时间近似指数分布时成立。实际系统如果存在突发流量，需要重新评估假设。
