import matplotlib.pyplot as plt

def plot_mean_amplitude(df, output_plot: str) -> None:
    """
    Строит график
    """
    plt.figure(figsize=(12, 6))
    plt.plot(
        df.index,
        df["mean_abs_amplitude"],
        marker="o",
        linestyle="-",
        color="steelblue",
        linewidth=2,
        markersize=6
    )

    plt.xlabel("Номер аудиофайла", fontsize=12, fontweight="bold")
    plt.ylabel("Средняя амплитуда (по модулю)", fontsize=12, fontweight="bold")
    plt.title("Зависимость средней амплитуды от порядка аудиофайлов", fontsize=14, fontweight="bold")
    plt.grid(True, alpha=0.3)
    plt.xticks(df.index)
    plt.tight_layout()

    plt.savefig(output_plot, dpi=300, bbox_inches="tight")
    print(f"График сохранён в {output_plot}")
    plt.show()