def tous_differents(nombres):
    """Renvoie True si tous les nombres sont distincts, False sinon."""
    seen = set()
    for nombre in nombres:
        if nombre in seen:
            return False
        seen.add(nombre)
    return True


if __name__ == "__main__":
    print(tous_differents([1, 5, 7, 9]))
    print(tous_differents([2, 4, 5, 5, 7, 9]))
