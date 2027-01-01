import matplotlib.pyplot as plt
import seaborn as sns


def plot_ranking(data, value_column, title, xlabel, save_path, color="#4c72b0"):
    """Draw and save a horizontal ranking of countries."""
    fig, ax = plt.subplots(figsize=(11, 7))
    sns.barplot(data=data, x=value_column, y="country", color=color, ax=ax)
    ax.set(title=title, xlabel=xlabel, ylabel="Country/entity")
    fig.tight_layout()
    fig.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.show()
