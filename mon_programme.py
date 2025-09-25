from mon_module import *

mon_inventaire=[]
total_inventaire=0
total_copie=0
total_autre_copie=0

ajouter_potion(mon_inventaire," invisibilité")
total_inventaire= additioner_potions(total_inventaire,1)

ma_copie= copier_inventaire(mon_inventaire)
total_copie=total_inventaire
mon_autre_copie= mon_inventaire #ça reste la meme liste, pas une copie
total_autre_copie=total_inventaire #vrai copie de la variable

ajouter_potion(mon_inventaire," guérison")
total_inventaire= additioner_potions(total_inventaire,1)

print("inventaire:", mon_inventaire, "total:", total_inventaire)
print("ma copie:", ma_copie, "total:", total_copie)
print("autre copie:",mon_autre_copie, "total:", total_autre_copie)
