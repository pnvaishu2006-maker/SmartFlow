import matplotlib.pyplot as plt


def generate_performance_charts(ranking, category_counts):

    # Employee Performance Bar Chart
    plt.figure(figsize=(8, 5))

    bars = plt.bar(ranking["Employee"], ranking["Score"])

    for bar in bars:
        average_score = ranking["Score"].mean()
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height + 1,
            f"{height:.0f}",
            ha="center"
        )
    plt.axhline(
        y=average_score,
        linestyle="--", 
        label=f"Average Score: {average_score:.1f}"
    )
    plt.legend()

    plt.title("Employee Performance Analysis")
    plt.xlabel("Employee")
    plt.ylabel("Performance Score")
    plt.ylim(0, 100)
    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig("data/performance_chart.png")
    plt.show()

    # Category Distribution Pie Chart
    plt.figure(figsize=(8, 5))

    category_counts.plot(kind="pie", autopct="%1.1f%%")

    plt.title("Employee Performance Category Distribution")
    plt.ylabel("")

    plt.tight_layout()
    plt.savefig("data/category_distribution.png")
    plt.show()