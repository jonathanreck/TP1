def fibonacci(limit):
    """Retourne les termes de la suite de Fibonacci strictement inférieurs à limit."""
    sequence = []
    a, b = 0, 1
    while a < limit:
        sequence.append(a)
        a, b = b, a + b
    return sequence


if __name__ == "__main__":
    print(*fibonacci(50), sep=", ")
