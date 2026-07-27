"""Part 1: Fibonacci benchmark for model selection and setup."""

import time


def calculate_fibonacci(n: int) -> int:
    """Calculate the nth Fibonacci number.

    Parameters
    ----------
    n : int
        The position in the Fibonacci sequence (0-based).

    Returns
    -------
    int
        The nth Fibonacci number.

    Raises
    ------
    ValueError
        If n is negative.
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")

    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def run_tests() -> None:
    test_cases = [0, 1, 2, 5, 10, 20, 30]
    print("Part 1: Fibonacci function test results")
    for n in test_cases:
        result = calculate_fibonacci(n)
        print(f"  n={n}: {result}")

    try:
        calculate_fibonacci(-1)
    except ValueError as exc:
        print(f"  n=-1: raised ValueError as expected ({exc})")


def benchmark() -> None:
    n = 30
    repetitions = 100_000
    start = time.perf_counter()
    for _ in range(repetitions):
        calculate_fibonacci(n)
    elapsed = time.perf_counter() - start
    print(f"\nBenchmark: {repetitions} calls for n={n} took {elapsed:.4f} seconds")
    print(f"Average per call: {elapsed / repetitions * 1e6:.1f} microseconds")


if __name__ == "__main__":
    run_tests()
    benchmark()
