"""
evaluator.py

Computes Precision, Recall and Accuracy.
"""


def evaluate(tp, fp, fn):

    precision = tp / (tp + fp) if (tp + fp) else 0

    recall = tp / (tp + fn) if (tp + fn) else 0

    accuracy = tp / (tp + fn) if (tp + fn) else 0

    print("=" * 50)

    print("Evaluation Report")

    print("=" * 50)

    print(f"True Positive : {tp}")

    print(f"False Positive: {fp}")

    print(f"False Negative: {fn}")

    print()

    print(f"Precision : {precision:.2%}")

    print(f"Recall    : {recall:.2%}")

    print(f"Accuracy  : {accuracy:.2%}")

    print("=" * 50)


if __name__ == "__main__":

    # Example values
    TP = 120
    FP = 4
    FN = 3

    evaluate(TP, FP, FN)