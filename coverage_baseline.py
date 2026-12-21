import argparse

from example.example import classify


def test_a():
    assert classify(10) == "positive"


def test_b():
    assert classify(50) == "positive"


def test_c():
    assert classify(-5) == "non-positive"


suites = {
    "A": [test_a, test_c],
    "B": [test_a, test_b, test_c],
    "C": [test_a, test_b]
}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "suite",
        choices=suites.keys()
    )

    args = parser.parse_args()

    for test in suites[args.suite]:
        test()