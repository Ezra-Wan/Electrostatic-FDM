# Electrostatic-FDM

本项目为《有限差分法求解静电场分布》课程作业基础版实现。

采用二维拉普拉斯方程的有限差分格式，利用 Jacobi 简单迭代法求解静电场电位分布。

## 功能

- Jacobi 简单迭代
- 电位分布伪彩图
- 收敛曲线分析

## 数学模型

二维静电场满足拉普拉斯方程：

d2phi/dx2 + d2phi/dy2 = 0

有限差分格式：

phi(i,j) = 1/4 * [phi(i+1,j) + phi(i-1,j) + phi(i,j+1) + phi(i,j-1)]

## 运行方法

conda activate electrostatic
python main.py

## 输出结果

程序运行后将在 figures 文件夹下生成：

- potential.png：电位分布图
- convergence.png：收敛曲线

