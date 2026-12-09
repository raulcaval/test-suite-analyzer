def calculate_metrics ( groups ):

    total_tests = sum (
        len( tests ) for tests in groups.values()
    )

    unique_traces = len( groups )

    redundant_groups = sum(
        1 for tests in groups.values()
        if len( tests ) > 1
    )

    excess_tests = total_tests - unique_traces

    redundancy_ratio = (
        excess_tests / total_tests
        if total_tests > 0
        else None
    )

    return {
        "total_tests": total_tests,
        "unique_traces": unique_traces,
        "redundant_groups": redundant_groups,
        "excess_tests": excess_tests,
        "redundancy_ratio": redundancy_ratio
    }


