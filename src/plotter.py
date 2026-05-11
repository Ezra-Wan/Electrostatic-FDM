import matplotlib.pyplot as plt


def plot_potential(phi, save_path):
    """
    绘制电位分布伪彩图。
    """

    plt.figure(figsize=(6, 5))
    plt.imshow(phi, origin="lower", cmap="jet")
    plt.colorbar(label="Potential / V")
    plt.title("Potential Distribution")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_convergence(errors, save_path):
    """
    绘制相邻两次迭代最大变化量随迭代次数变化曲线。
    """

    plt.figure(figsize=(6, 5))
    plt.semilogy(errors)
    plt.title("Convergence Curve")
    plt.xlabel("Iteration")
    plt.ylabel("Maximum Potential Change")
    plt.grid(True)
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()
