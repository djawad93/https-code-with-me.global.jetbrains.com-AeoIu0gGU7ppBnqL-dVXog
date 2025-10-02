import random

def initialiser_sac():
    """Initialise le sac avec quelques objets déjà présents."""
    return ["potion scintillante", "clé mystérieuse", "boule brillante", "squelette miniature"]

def ajouter_objets(sac, nouveaux_objets):
    """Ajoute une liste d'objets au sac."""
    sac.extend(nouveaux_objets)

def afficher_sac(sac):
    """Affiche le contenu du sac."""
    print("Contenu du sac :")
    for i, obj in enumerate(sac, start=1):
        print(f"{i}. {obj}")

def contient_chiffre_ou_b(objet):
    """Vérifie si l'objet contient un chiffre ou la lettre 'b' (minuscule)."""
    for caractere in objet:
        if caractere.isdigit() or caractere == 'b':
            return True
    return False

def sac_plein(sac):
    """Retourne True si le sac contient 15 objets ou plus."""
    return len(sac) >= 15

def tri_automatique(sac): #code inspirer de chatgpt
    """Retire tous les objets contenant un chiffre ou la lettre 'b'."""
    sac[:] = [obj for obj in sac if not contient_chiffre_ou_b(obj)]
    print("Tri automatique effectué : objets avec chiffre ou 'b' retirés.")
    return sac

def tri_personnalise(sac, objet_a_retirer):
    """Retire un objet précis du sac, si présent."""
    if objet_a_retirer in sac:
        sac.remove(objet_a_retirer)
        print(f"Objet '{objet_a_retirer}' retiré du sac.")
    else:
        print(f"L'objet '{objet_a_retirer}' n'est pas dans le sac.")
    return sac

def melanger_sac(sac):
    """Mélange aléatoirement les objets dans le sac."""
    random.shuffle(sac)
    print("Le sac a été mélangé.")
    return sac

def choisir_objet_au_hasard(sac):
    """Choisit un objet aléatoire dans le sac."""
    return random.choice(sac)

def verifier_devine(objet, devine): #code inspiré de AI
    """Vérifie si la devinette est correcte."""
    return objet.lower() == devine.lower()

def trier_sac_alphabetique(sac):
    """Trie le sac par ordre alphabétique."""
    sac.sort()
    print("Le sac a été trié par ordre alphabétique.")
    return sac

def chasse_au_tresor():
    sac = initialiser_sac()
    afficher_sac(sac)

    # Boucle d'exploration et ajout d'objets
    while True:
        print("\nZigomar part explorer un nouveau lieu.")
        nouveaux_objets = input("Liste d'objets à ramasser (séparés par une virgule, ou 'fin' pour terminer): ")
        if nouveaux_objets.lower() == "fin":
            break
        objets_liste = [obj.strip() for obj in nouveaux_objets.split(",") if obj.strip()]
        ajouter_objets(sac, objets_liste)
        afficher_sac(sac)

        # Tri si sac trop plein
        if sac_plein(sac):
            print("\nLe sac est trop plein! Zigomar doit faire un tri.")
            choix = input("Voulez-vous faire un tri automatique (a) ou personnalisé (p)? ")
            if choix.lower() == 'a':
                tri_automatique(sac)
            elif choix.lower() == 'p':
                afficher_sac(sac)
                objet_retirer = input("Quel objet voulez-vous retirer? ")
                tri_personnalise(sac, objet_retirer)
            else:
                print("Choix non reconnu, aucun tri effectué.")
            afficher_sac(sac)

    # Mini-quiz farfelu
    print("\nLa chasse est terminée! Mini-quiz de Zigomar:")
    melanger_sac(sac)
    afficher_sac(sac)
    objet_choisi = choisir_objet_au_hasard(sac)
    devine = input("Zigomar doit deviner un objet au hasard du sac, entre son nom: ")

    if verifier_devine(objet_choisi, devine):
        print("Zigomar saute de joie! Merci!")
    else:
        print(f"Mauvaise réponse... L'objet était '{objet_choisi}'. Zigomar grogne...")

    # Tri final obligatoire
    print("\nZigomar veut que le sac soit parfaitement trié.")
    sac = trier_sac_alphabetique(sac)
    afficher_sac(sac)
    print("Mission accomplie! Le sac est prêt pour la prochaine aventure.")

# Lancer la chasse au trésor
if __name__ == "__main__":
    chasse_au_tresor()

