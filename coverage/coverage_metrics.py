import json
import sys


def calculate_coverage(path):

    with open(path) as file:
        data = json.load(file)

    totals = data["totals"]

    line_coverage = (
        totals["covered_lines"]
        / totals["num_statements"]
    )

    branch_coverage = (
        totals["covered_branches"]
        / totals["num_branches"]
        if totals["num_branches"] > 0
        else None
    )

    print(f"Line coverage: {line_coverage:.2%}")

    if branch_coverage is not None:
        print(f"Branch coverage: {branch_coverage:.2%}")
    else:
        print("Branch coverage: N/A")


if __name__ == "__main__":
    calculate_coverage(sys.argv[1])