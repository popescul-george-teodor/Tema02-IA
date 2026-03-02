import matplotlib.pyplot as plt
import seaborn as sns


def main():
    tips = sns.load_dataset("tips")
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    colors = tips["sex"].map({"Male": "blue", "Female": "red"})
    axes[0, 0].scatter(tips["total_bill"], tips["tip"], c=colors, cmap="viridis")
    axes[0, 0].set_title("Total Bill vs. Tip")
    axes[0, 0].set_xlabel("Total Bill")
    axes[0, 0].set_ylabel("Tip")

    sns.boxplot(
        data=tips,
        x="day",
        y="total_bill",
        order=["Thur", "Fri", "Sat", "Sun"],
        ax=axes[0, 1],
    )
    axes[0, 1].set_title("Total Bill Distribution by Day")
    axes[0, 1].set_xlabel("Day")
    axes[0, 1].set_ylabel("Total Bill")

    sns.histplot(data=tips, x="tip", hue="time", kde=True, ax=axes[1, 0])
    axes[1, 0].set_title("Tip Distribution by Time")
    axes[1, 0].set_xlabel("Tip")
    axes[1, 0].set_ylabel("Count")

    sns.barplot(
        data=tips,
        x="day",
        y="tip",
        order=["Thur", "Fri", "Sat", "Sun"],
        ax=axes[1, 1],
    )
    axes[1, 1].set_title("Average Tip by Day")
    axes[1, 1].set_xlabel("Day")
    axes[1, 1].set_ylabel("Average Tip")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
