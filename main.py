from Vehicules import Voiture
from Grille import Plateau
from Solveur import Solveur

def main():
    """ fonctionnement du jeu

    Précondition :
    Exemple(s) :
    $$$
    """
    
    configuration_choix = input("Veuiller choisir une configuration (N1,N2,N38,N39,N40): ")
    plateau = Plateau(configuration_choix)
    plateau.position_initiale_voitures()
    plateau.affiche_grille()
    choix_solve = input("Souhaite-vous une solution du plateau actuelle (Y/N): ")
    def trouve_vehicule(type_voiture:str)->"Voiture":
        """ renvoie l'instance de la voiture rechercher type_voiture sinon None 

        Précondition :
        Exemple(s) :
        $$$
        """
        for ligne in range(6):
            for col in range(6):
                case = plateau.grille[ligne][col]
                if case != 0 and case.type_voiture == type_voiture:
                    return case 
   
    if choix_solve == "Y":
        s = Solveur(plateau)
        solution = s.solution()
        if solution:
            print(f"SOLUTION TROUVÉE en {len(solution)} coups :")
            for (type_voiture, direction) in solution:
                print(f"- Déplacer {type_voiture} vers {direction}")
        else:
            print("pas de solution possible")
    
    
    else:
                
        
        while True :
            main_voiture = trouve_vehicule("X")
            if plateau.est_gagner(main_voiture):
                print("") #pour espace la grille et le texte de victoire  lors de la victoire
                print("Bravo vous avez resolue le niveau")
                break #pour arreter ma boucle dans le cas ou la voiture rouge est arriver a la sortie
            choix_voiture = input("Quelle voiture deplacer saisie la lettre(ex : A): ")
        
            voiture = trouve_vehicule(choix_voiture)
            if voiture is not None:
                if voiture.orientation == "H":
                    direction = input("Entrer la direction (left/right): ")
                elif voiture.orientation == "V":
                    direction = input("Entrer la direction (up/down): ")
                plateau.move(voiture,direction)
                plateau.affiche_grille()
        
main()
            

                
        