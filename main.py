import os

from src.solver import solve_laplace
from src.plotter import plot_potential, plot_convergence


def main():
    os.makedirs("figures", exist_ok=True)

    grid_size = 50
    tolerance = 1e-4
    max_iter = 10000

    phi, errors = solve_laplace(
        grid_size=grid_size,
        tolerance=tolerance,
        max_iter=max_iter
    )

    plot_potential(phi, "figures/potential.png")
    plot_convergence(errors, "figures/convergence.png")

    print("计算完成！")
    print(f"网格规模：{grid_size} x {grid_size}")
    print(f"迭代次数：{len(errors)}")
    print(f"最终最大变化量：{errors[-1]:.6e}")


if __name__ == "__main__":
    main()
