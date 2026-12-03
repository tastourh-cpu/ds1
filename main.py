ls = []
etats = []
print("==== GESTION DES TACHES ====")

ch = -1

while ch != 0:
    print("\n1. Ajoute une tache   2. Afficher   3. Rechercher   4. Modifier   5. Supprimer   6. Terminer une tache   0. Quitter")
    ch = int(input("Votre choix: "))

    if ch == 1:
        titre = input("Donner le titre: ")
        if titre == "":
            print("Erreur: le titre est vide")
        else:
            ls.append(titre)
            etats.append("À faire")
            print("Tâche ajoutée avec succès!")

    elif ch == 2:
        if not ls:
            print("Aucune tâche enregistrée")
        else:
            print("Liste des tâches:")
            for i in range(len(ls)):
                print(i + 1, "-", ls[i], "[", etats[i], "]")

    elif ch == 3:
        titre_rech = input("Donner le titre a rechercher: ")
        if titre_rech in ls:
            print("Le titre existe!")
        else:
            print("Le titre n'existe pas.")

    elif ch == 4:
        if not ls:
            print("Aucune tâche à modifier")
        else:
            for i in range(len(ls)):
                print(i + 1, "-", ls[i], "[", etats[i], "]")
            try:
                num = int(input("Numéro de la tâche à modifier: "))
                if 1 <= num <= len(ls):
                    nouveau = input("Nouveau titre: ").strip()
                    if nouveau == "":
                        print("Erreur: le titre est vide")
                    else:
                        ls[num - 1] = nouveau
                        print("Tâche modifiée avec succès!")
                else:
                    print("Erreur: numéro inexistant")
            except ValueError:
                print("Erreur: veuillez entrer un nombre")

    elif ch == 5:
        if not ls:
            print("Aucune tâche à supprimer")
        else:
            for i in range(len(ls)):
                print(i + 1, "-", ls[i], "[", etats[i], "]")
            try:
                num = int(input("Numéro de la tâche à supprimer: "))
                if 1 <= num <= len(ls):
                    conf = input("Confirmer la suppression (o/n): ").strip().lower()
                    if conf == "o":
                        ls.pop(num - 1)
                        etats.pop(num - 1)
                        print("Tâche supprimée!")
                    else:
                        print("Suppression annulée")
                else:
                    print("Erreur: numéro inexistant")
            except ValueError:
                print("Erreur: veuillez entrer un nombre")

    elif ch == 6:
        if not ls:
            print("Aucune tâche à terminer")
        else:
            for i in range(len(ls)):
                print(i + 1, "-", ls[i], "[", etats[i], "]")
            try:
                num = int(input("Numéro de la tâche à terminer: "))
                if 1 <= num <= len(ls):
                    etats[num - 1] = "Terminée"
                    print("Tâche marquée comme terminée!")
                else:
                    print("Erreur: numéro inexistant")
            except ValueError:
                print("Erreur: veuillez entrer un nombre")

    elif ch == 0:
        print("Au revoir!")

    else:
        print("Erreur: choix invalide")