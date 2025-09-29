
"""
Module pour vérifier si une chaîne est un palindrome (approche pythonique).
"""

import unicodedata

def ispalindrome(s: str) -> bool:
    """
    Vérifie si la chaîne s est un palindrome, sans tenir compte des accents,
    de la casse, des espaces et de la ponctuation.
    """
    # Normaliser en NFD (sépare lettre et accent)
    s = unicodedata.normalize('NFD', s)
    # Supprimer tous les caractères de catégorie 'Mn' (diacritiques)
    s = s.translate({ord(c): None for c in s if unicodedata.category(c) == 'Mn'})
    # Garder uniquement alphanumériques
    s = ''.join(c for c in s if c.isalnum())
    # Casse insensible
    s = s.casefold()
    # Vérifier palindrome
    return s == s[::-1]

def main():
    """
    Fonction principale de test de la fonction ispalindrome.
    """
    str1 = "kayak"
    if ispalindrome(str1):
        print(f"{str1} est un palindrome")
    else:
        print(f"{str1} n'est pas un palindrome")
    for p in ["radar", "kayak", "level", "rotor", "civique", "python"]:
        print(f"{p} est un palindrome" if ispalindrome(p) else f"{p} n'est pas un palindrome")

if __name__ == "__main__":
    main()
