def ajouter_potion(inventaire: list[str],potion:str)-> None:
    """
    fonction pour ajouter une potion dans l'inventaire
    :param inventaire: liste de potions
    :param potion: nouvelle potion
    """
    inventaire.append(potion)
    print(f"La potion{potion} a été ajoutée dans l'inventaire.")

def copier_inventaire(inventaire: list[str])->list[str]:
    """
    fonction pour copier dans l'inventaire
    :param inventaire: liste de potions
    :return: une copie de la liste de potions
    """
    copie= inventaire.copy()
    return copie

def additioner_potions(total: int, nb:int)-> int:
    """
    fonction pour additioner les potions de l'inventaire
    :param total: total précédent
    :param nb: nb à ajouter
    :return: nouveau total
    """

    total +=nb
    return total
