fonction initialiser_sac():
    retourne ["potion scintillante", "clé mystérieuse", "boule brillante", "squelette miniature"]

fonction ajouter_objets(sac, nouveaux_objets):
    pour chaque objet dans nouveaux_objets:
        ajouter objet à sac

fonction afficher_sac(sac):
    afficher "Contenu du sac :"
    pour i de 1 à longueur de sac:
        afficher i et sac[i-1]

fonction contient_chiffre_ou_b(objet):
    pour chaque caractere dans objet:
        si caractere est un chiffre OU caractere == 'b':
            retourner vrai
    retourner faux

fonction sac_plein(sac):
    si longueur de sac >= 15:
        retourner vrai
    sinon:
        retourner faux

fonction tri_automatique(sac):
    pour chaque objet dans copie de sac:
        si contient_chiffre_ou_b(objet) est vrai:
            retirer objet de sac
    afficher "Tri automatique effectué : objets avec chiffre ou 'b' retirés."
    retourner sac

fonction tri_personnalise(sac, objet_a_retirer):
    si objet_a_retirer est dans sac:
        retirer objet_a_retirer de sac
        afficher "Objet '{objet_a_retirer}' retiré du sac."
    sinon:
        afficher "L'objet '{objet_a_retirer}' n'est pas dans le sac."
    retourner sac

fonction melanger_sac(sac):
    mélanger sac aléatoirement
    afficher "Le sac a été mélangé."
    retourner sac

fonction choisir_objet_au_hasard(sac):
    retourner un objet aléatoire dans sac

fonction verifier_devine(objet, devine):
    si objet en minuscules == devine en minuscules:
        retourner vrai
    sinon:
        retourner faux

fonction trier_sac_alphabetique(sac):
    trier sac par ordre alphabétique
    afficher "Le sac a été trié par ordre alphabétique."
    retourner sac

fonction chasse_au_tresor():
    sac = initialiser_sac()
    afficher_sac(sac)

    boucle infinie:
        afficher "Zigomar part explorer un nouveau lieu."
        demander à l'utilisateur la liste d'objets à ramasser (séparés par virgule) ou 'fin' pour arrêter
        si entrée == "fin":
            sortir de la boucle
        séparer la chaîne en liste objets_liste (enlevant les espaces)
        ajouter_objets(sac, objets_liste)
        afficher_sac(sac)

        si sac_plein(sac):
            afficher "Le sac est trop plein! Zigomar doit faire un tri."
            demander à l'utilisateur: tri automatique (a) ou personnalisé (p)?
            si choix == 'a':
                tri_automatique(sac)
            sinon si choix == 'p':
                afficher_sac(sac)
                demander à l'utilisateur quel objet retirer
                tri_personnalise(sac, objet_choisi)
            sinon:
                afficher "Choix non reconnu, aucun tri effectué."
            afficher_sac(sac)

    afficher "La chasse est terminée! Mini-quiz de Zigomar:"
    melanger_sac(sac)
    afficher_sac(sac)
    objet_choisi = choisir_objet_au_hasard(sac)
    demander à Zigomar de deviner l'objet choisi

    si verifier_devine(objet_choisi, devine):
        afficher "Zigomar saute de joie! Merci!"
    sinon:
        afficher "Mauvaise réponse... L'objet était '{objet_choisi}'. Zigomar grogne..."

    afficher "Zigomar veut que le sac soit parfaitement trié."
    trier_sac_alphabetique(sac)
    afficher_sac(sac)
    afficher "Mission accomplie! Le sac est prêt pour la prochaine aventure."

fin de la fonction chasse_au_tresor

Lancer chasse_au_tresor()


    