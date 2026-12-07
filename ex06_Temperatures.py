def convert_temperature(temp_str):
    """Convertit une température terminée par C ou F vers l'autre unité."""
    cleaned = temp_str.strip()
    if len(cleaned) < 2:
        raise ValueError("Format invalide. Utilisez un nombre suivi de C ou F (ex. 45F, 102C).")

    unit = cleaned[-1].upper()
    value = float(cleaned[:-1].strip())

    if unit == "C":
        return (value * 9 / 5) + 32, "Fahrenheit"
    if unit == "F":
        return (value - 32) * 5 / 9, "Celsius"

    raise ValueError("Unité non reconnue. Utilisez C pour Celsius ou F pour Fahrenheit.")


def format_temperature(value):
    """Formate la température sans décimale inutile si elle est entière."""
    rounded = round(value, 2)
    return str(int(rounded) if rounded.is_integer() else rounded)


if __name__ == "__main__":
    saisie = input("Température à convertir (ex. 45F, 102C) : ")
    try:
        resultat, unite_cible = convert_temperature(saisie)
    except ValueError as err:
        print(f"Erreur : {err}")
    else:
        print(f"La température en {unite_cible} est de {format_temperature(resultat)} degrés.")
