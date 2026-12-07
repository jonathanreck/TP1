def fizzbuzz(limit=50):
    """Retourne les valeurs FizzBuzz pour les entiers de 1 à limit (inclus)."""
    result = []
    for n in range(1, limit + 1):
        label = ""
        if n % 3 == 0:
            label += "Fizz"
        if n % 5 == 0:
            label += "Buzz"
        result.append(label or str(n))
    return result


if __name__ == "__main__":
    for item in fizzbuzz(50):
        print(item)
