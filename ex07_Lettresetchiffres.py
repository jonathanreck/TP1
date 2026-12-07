def count_letters_and_digits(text):
    """Compte le nombre de lettres et de chiffres dans une chaîne."""
    letters = 0
    digits = 0
    for char in text:
        if char.isalpha():
            letters += 1
        elif char.isdigit():
            digits += 1
    return letters, digits


if __name__ == "__main__":
    chaine = input("Saisissez une chaîne : ")
    lettres, chiffres = count_letters_and_digits(chaine)
    print(f"Lettres {lettres}")
    print(f"Chiffres {chiffres}")
