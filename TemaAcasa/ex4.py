import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


def main():
    iris = sns.load_dataset("iris")
    # Generează un pairplot complet al dataset-ului Iris cu hue='species' și diag_kind='kde'. Adăugați un titlu cu plt.suptitle.
    sns.pairplot(iris, hue="species", diag_kind="kde")
    plt.suptitle("Pairplot Iris Dataset")
    plt.show()
    # Creează o figură separată cu 4 subploturi (1×4), câte un violinplot pentru fiecare variabilă numerică din Iris (sepal_length, sepal_width, petal_length, petal_width), cu hue='species' și split=False.
    fig, axes = plt.subplots(1, 4, figsize=(12, 3))
    sns.violinplot(
        data=iris, x="species", y="sepal_length", hue="species", split=False, ax=axes[0]
    )
    sns.violinplot(
        data=iris, x="species", y="sepal_width", hue="species", split=False, ax=axes[1]
    )
    sns.violinplot(
        data=iris, x="species", y="petal_length", hue="species", split=False, ax=axes[2]
    )
    sns.violinplot(
        data=iris, x="species", y="petal_width", hue="species", split=False, ax=axes[3]
    )
    plt.show()


if __name__ == "__main__":
    main()
