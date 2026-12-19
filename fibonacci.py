def fibonacci(n):
    """Return a list with the first n numbers of the Fibonacci sequence."""
    sequence = []
    a, b = 0, 1
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence


if __name__ == "__main__":
    n = int(input("How many Fibonacci numbers do you want? "))
    print(", ".join(str(x) for x in fibonacci(n)))
