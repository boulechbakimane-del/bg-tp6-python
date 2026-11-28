

import json  # Import d'un module existant (slides 45 à 49) : json sert à afficher du JSON (slide 33)


C = [  # Liste (slide 26) de dictionnaires (slide 32), affectée à la variable C (slide 23)
    {"nom": "compte1", "solde": 3000},  
    {"nom": "compte2", "solde": 500}, 
    {"nom": "compte3", "solde": 1000},  
]  # Fin de la liste (slide 26)


# 3. Fonction deposer : ajoute de l'argent à un compte
def deposer(c: dict, somme: float):  # Fonction avec paramètres typés (slides 40 et 41)
    if not isinstance(somme, (int, float)) or somme <= 0:  # Condition (slide 35) + opérateurs logiques not/or et rationnel (slide 34) pour valider le montant
        return {"erreur": "montant invalide"}  # Montant refusé : on retourne un dictionnaire JSON d'erreur (slide 31)
    c["solde"] = c["solde"] + somme  # Modification d'une valeur du dictionnaire (slide 31) ; c est passé par référence donc le compte original change (slide 40)
    return {"compte": c["nom"], "solde": c["solde"]}  # Retour du compte au format JSON (slide 33)


# 3. Fonction retirer : enlève de l'argent à un compte
def retirer(c: dict, somme: float):  # Fonction avec paramètres typés (slides 40 et 41)
    if not isinstance(somme, (int, float)) or somme <= 0: 
        return {"erreur": "montant invalide"}  
    if somme > c["solde"]:  # Condition (slide 35) 
        return {"erreur": "solde insuffisant"} 
    c["solde"] = c["solde"] - somme  
    return {"compte": c["nom"], "solde": c["solde"]}  #


# 4. Fonction afficher : solde total de tous les comptes
def afficher(c: list):  # Fonction avec un paramètre de type list (slides 40 et 41)
    total = 0  # Variable locale qui va cumuler les soldes (slides 24 et 43)
    for compte in c:  # Boucle for : (slide 38)
        total += compte["solde"]  #
    return {"total": total} 


# 5. Fonction filtre1000 : comptes avec un solde >= 1000
def filtre1000(c: list):  # Fonction avec un paramètre de type list (slides 40 et 41)
    return [{"compte": x["nom"], "solde": x["solde"]} for x in c if x["solde"] >= 1000]  


# 6. Fonction trier : comptes triés par solde décroissant
def trier(c: list): 
    tries = sorted(c, key=lambda x: x["solde"], reverse=True)  # sorted avec une fonction lambda comme clé (slide 42) ; reverse=True = ordre décroissant
    return [{"compte": x["nom"], "solde": x["solde"]} for x in tries] 


# Point d'entrée du programme (slide 55)
if __name__ == "__main__":  # Ce bloc ne s'exécute que si on lance directement le fichier (slide 55)
    print(json.dumps(deposer(C[0], 500)))  # On dépose 500 sur compte1 ; json.dumps transforme en texte JSON (slide 33)
    print(json.dumps(retirer(C[1], 200)))  
    print(json.dumps(retirer(C[1], 99999)))  
    print(json.dumps(deposer(C[2], -50)))  
    print(json.dumps(afficher(C))) 
    print(json.dumps(filtre1000(C)))  
    print(json.dumps(trier(C)))  