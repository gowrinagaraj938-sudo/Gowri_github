def fibonacci(n):
    """Return the first n Fibonacci numbers."""
    if n < 0:
        raise ValueError("n must be greater than or equal to 0")

    sequence = []
    a, b = 0, 1

    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b

    return sequence


if __name__ == "__main__":
    count = int(input("Enter the number of Fibonacci terms: "))
    print(fibonacci(count))
