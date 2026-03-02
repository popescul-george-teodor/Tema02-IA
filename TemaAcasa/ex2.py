import seaborn as sns


def main():
    tips = sns.load_dataset("tips")
    print(tips)

    print(tips.groupby("sex").mean(numeric_only=True)["tip"])

    tips["procent_bascis"] = tips["tip"] / tips["total_bill"] * 100
    print("After modification:\n", tips)
    print("Most generous customers:\n", tips.nlargest(5, "procent_bascis"))
    print("Tips per smoker and day:\n", tips.groupby(["smoker", "day"]).value_counts())


if __name__ == "__main__":
    main()
