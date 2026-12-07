def parse_number(value):
    """Convertit une chaîne en int si possible, sinon en float."""
    try:
        return int(value)
    except ValueError:
        return float(value)


def median_of_three(a, b, c):
    """Retourne la médiane de trois nombres."""
    return sorted((a, b, c))[1]


if __name__ == "__main__":
    a = parse_number(input("Premier nombre : "))
    b = parse_number(input("Deuxième nombre : "))
    c = parse_number(input("Troisième nombre : "))
    print("Médiane des trois nombres :")
    print(median_of_three(a, b, c))
