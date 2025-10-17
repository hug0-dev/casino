import random
import json
import os
import datetime

levels = [
    {"range": 10, "essais_max": 3},
    {"range": 20, "essais_max": 5},
    {"range": 30, "essais_max": 7},
]

solde = 10

def jeu(niveau, miseDepart):
    nb_aleatoire = random.randint(1, levels[niveau]['range'])
    # print(nb_aleatoire)
    essais_max = levels[niveau]['essais_max']
    essai = 0
    global solde

    while essai < essais_max :
        try:
            nombre = int(input("Donner un nombre entre 1 - " + str(levels[niveau]['range']) + " ? "))
            if nombre == nb_aleatoire :
                solde += miseDepart
                print('Vous avez gagner le nombre était ' + str(nb_aleatoire))
                return True
            elif nombre > nb_aleatoire and nombre < levels[niveau]['range'] : 
                print('Nombre trop grand')
            elif nombre < nb_aleatoire : 
                print('Nombre trop petit')
            elif nombre > levels[niveau]['range'] :
                print("Choisir une nombre entre 1 - " + str(levels[niveau]['range']))
            essai += 1
        except ValueError:
            print("Votre nombre est invalide")
        except KeyboardInterrupt:
            print("\nProgramme interrompu par l'utilisateur.")
            exit()

    solde -= miseDepart
    print('Vous avez perdu')
    return False

def save(nom, solde, niveau, resultat) :
    data = load(nom, solde, niveau, resultat)
    with open("data.json", "w") as f:
        json.dump(data, f, indent=4)

def load(nom, solde, niveau, resultat) : 
    if os.path.exists("data.json"):
        with open('data.json') as file:
            data = json.load(file)
    else:
        data = {}

    if nom in data:
        numGame = max(map(int, data[nom].keys())) + 1
        data2 = {
            "solde": 10,
            "solde_final": solde,
            "niveau": niveau,
            "win": resultat,
            "date": str(datetime.datetime.now())
        }
        data[nom][numGame] = data2
    else :
        data[nom] = {
            "1": {
                "solde": 10,
                "solde_final": solde,
                "niveau": niveau,
                "win": resultat,
                "date": str(datetime.datetime.now())
            }
        }
    return data

def main() : 
    global solde
    niveau = 0

    nom = input("Quel est votre nom ? ")
    while solde > 0 and niveau < len(levels):
        while True:
            try:
                miseDepart = int(input("Quel est votre mise de départ ? (" + str(solde) + ") "))
                if miseDepart > solde :
                    print('Mise supérieure au solde (' + str(solde) + ')')
                else :
                    break
            except ValueError:
                print("Votre mise est invalide")
            except KeyboardInterrupt:
                print("\nProgramme interrompu par l'utilisateur.")
                exit()

        victoire = jeu(niveau, miseDepart)
        if victoire :
                niveau += 1
                if niveau < len(levels) :
                    print("Bravo ! Passage au niveau suivant !")
                    print("Nouveau solde " + str(solde))
                else : 
                    save(nom, solde, niveau, True)
                    print("Vous avez terminé tous les niveaux !")
                    print('Votre solde final ' + str(solde))
        else : 
            save(nom, solde, niveau, False)
            break

if __name__ == "__main__" :
    main()