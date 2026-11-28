# Les données : une liste (slide 26) de tuples (slide 28), affectée à la variable students (slide 23)
students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3),
]


# Fonction B : déclaration avec un paramètre float et typage du retour (slides 40 et 41)
def B(note: float) -> bool:
    # Opérateur rationnel >= (slide 34) : True si la note est au moins 10, sinon False (booléen, slide 24)
    return note >= 10


# Fonction A : appelle B, retourne le résultat JSON, sans print (slides 40 et 41)
def A(students: list) -> list:
    resultats = []  # Liste vide pour stocker les résultats (slide 26)

    # Boucle for : on parcourt chaque tuple de la liste (slide 38)
    for etudiant in students:
        mat = etudiant[0]  # Matricule lu avec son index 0 (accès à un tuple, slide 28)
        note = float(etudiant[3])  # Note lue avec l'index 3, convertie en float (slides 24 et 28)

        # Condition if / else (slide 35) : on appelle B avec la note (slide 40)
        if B(note):
            decision = "ADMIS"
        else:
            decision = "AJOURNE"

        # Dictionnaire clé:valeur (slide 31) ajouté à la liste avec append (slide 27)
        resultats.append({"mat": mat, "result": decision})

    # On retourne la liste de dictionnaires, c'est-à-dire le résultat JSON (slides 32 et 33)
    return resultats


# Fonction C : appelle B et affiche les résultats avec print() (slide 40)
def C():
    # Boucle for sur la liste de tuples (slide 38)
    for etudiant in students:
        mat = etudiant[0]  # Accès à un tuple par index (slide 28)
        note = float(etudiant[3])  # Note de l'étudiant (slides 24 et 28)

        # Appel de B puis condition if / else (slides 35 et 40) ; f-string (slide 55)
        if B(note):
            print(f"{mat}: ADMIS")
        else:
            print(f"{mat}: AJOURNE")


# Point d'entrée du programme (slide 55)
if __name__ == "__main__":  # Ce bloc ne s'exécute que si on lance directement le fichier (slide 55)
    print(A(students))  # Résultat de A : liste de dictionnaires (slides 32 et 33)
    C()  # Affichage ligne par ligne (slide 40)