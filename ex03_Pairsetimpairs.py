def count_even_odd(numbers):
    """Compte le nombre d'entiers pairs et impairs dans une collection."""
    even_count = 0
    odd_count = 0
    for n in numbers:
        if n % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return even_count, odd_count


if __name__ == "__main__":
    nombres = (1, 2, 3, 4, 5, 6, 7, 8, 9)
    pairs, impairs = count_even_odd(nombres)
    print(f"Nombre de nombres pairs : {pairs}")
    print(f"Nombre de nombres impairs : {impairs}")
