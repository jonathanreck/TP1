def find_divisible_numbers(start=1500, end=2700):
    """Retourne les nombres entre start et end (inclus) divisibles par 7 et multiples de 5."""
    return [n for n in range(start, end + 1) if n % 7 == 0 and n % 5 == 0]


if __name__ == "__main__":
    print(*find_divisible_numbers(), sep=",")
