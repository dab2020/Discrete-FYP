
import matplotlib.pyplot as plt

def plotresults(scoresA, scoresB, deptA, deptB, R):
    x = list(range(1, 14))

    posA = []
    posB = []

    for i in x:
        posA.append(i - 0.2)
        posB.append(i + 0.2)

    plt.figure(figsize=(12, 6))

    plt.bar(posA, scoresA, width=0.4,
            label="Department " + str(deptA))

    plt.bar(posB, scoresB, width=0.4,
            label="Department " + str(deptB))

    plt.axhline(2, color="red", linestyle="--")
    plt.axhline(-2, color="red", linestyle="--")

    plt.xticks(x)
    plt.xlabel("Triad Class")
    plt.ylabel("Z-Score")
    plt.title("Network Motif Comparison - R = " + str(R))
    plt.legend()

    plt.tight_layout()
    plt.savefig("motif_comparison.png")
    plt.show()
