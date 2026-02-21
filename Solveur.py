from Vehicules import Voiture
from Grille import Plateau
from apqueue import *
class Solveur:
    """ solveur de configuration donnees.

    Exemple(s) :
    $$$ 
    """
    def __init__(self,plateau_initiale:"Plateau")->None:
        """ initialise les attributs de la classe

        Précondition :
        Exemple(s) :
        $$$
        """
        self.plateau_initiale = plateau_initiale
    
    def trouve_vehicule(self,type_voiture:str,plateau:"Plateau")->"Voiture":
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
    
    def tous_les_voitures(self,plateau:"Plateau")->list:
        """ renvoie une liste qui contient tous les voitures presents sur le plateau sans doublons

        Précondition :
        Exemple(s) :
        $$$
        """
        liste_voitures = []
        for ligne in range(6):
            for col in range(6):
                case = plateau.grille[ligne][col]
                if case != 0 and case not in liste_voitures:
                    liste_voitures.append(case)        
        return liste_voitures
    
    def copie_plateau(self,plateau:"Plateau")->"Plateau":
        """ renvoie une copie du plateau

        Précondition :
        Exemple(s) :
        $$$
        """
        nouveau_plateau = Plateau(plateau.configuration)
        nouveau_plateau.grille = [[0 for _ in range(6)] for _ in range(6)]
        listes_voitures = self.tous_les_voitures(plateau)
        for voiture in listes_voitures:
            nouvelle_voiture = Voiture(voiture.type_voiture,voiture.position,voiture.orientation)
            ligne,col = voiture.position
            if voiture.orientation == "V":
                for offset in range(voiture.taille):
                    nouveau_plateau.grille[ligne + offset][col] = nouvelle_voiture
            else: #pour une voiture horizentale
                for offset in range(voiture.taille):
                    nouveau_plateau.grille[ligne][col + offset] = nouvelle_voiture
        return nouveau_plateau
    
    def affiche_etat(self,plateau:"Plateau")->None:
        """ affiche l'etat du plateau

        Précondition :
        Exemple(s) :
        $$$
        """
        plateau.affiche_grille()
    
    def est_gagnant(self,plateau:"Plateau")->bool:
        """ retourne True ssi la voiture rouge est a la sortie

        Précondition :
        Exemple(s) :
        $$$
        """
        main_voiture = self.trouve_vehicule("X",plateau)
        return plateau.est_gagner(main_voiture)
    
    def voiture_equivalente(self,voiture:"Voiture",plateau:"Plateau")->"Voiture":
        """ renvoie une voiture equivalente dans le plateau

        Précondition :
        Exemple(s) :
        $$$
        """
        for v in self.tous_les_voitures(plateau):
            if v == voiture:
                return v
        return None
        
      
    def generer_successeur(self,plateau:"Plateau")->tuple:
        """  Génère tous les plateaux atteignables en un seul coup depuis le plateau courant.
             Retourne une liste de tuples (plateau_suivant, (type_voiture, direction)).
             
        Précondition :
        Exemple(s) :
        $$$
        """
        successeurs = []
        listes_vehicules = self.tous_les_voitures(plateau)
        for voiture in listes_vehicules:
            if voiture.orientation == "V":
                direction_possible = ["up","down"]
            else:
                direction_possible = ["left","right"]
            
            for direction in direction_possible:
                plateau_temp = self.copie_plateau(plateau)
                voiture_temp = self.voiture_equivalente(voiture,plateau_temp)
                if plateau_temp.mouvement_possible(voiture_temp,direction):
                    plateau_temp.move(voiture_temp,direction)
                    successeurs.append((plateau_temp,(voiture.type_voiture,direction)))
        return successeurs
    
    def solution(self)->list:
        """
        ressout la grille avec le parcour en largeur(BFS). Si une solution est possible
        retourne une liste de mouvements des voitures qui ont permis d'arriver a la solution.
        sinon None.

        Précondition :
        Exemple(s) :
        $$$
        """
        deja_visite = set()
        file = ApQueue()
        plateau_init = self.copie_plateau(self.plateau_initiale)
        file.enqueue((plateau_init,[]))
        while not file.is_empty():
            plateau_courant,chemin = file.dequeue()
            cle = str(plateau_courant)
            if cle in deja_visite:
                continue
            if self.est_gagnant(plateau_courant):
                return chemin
            deja_visite.add(cle)
            for (plateau_suivant,(type_vehicule,direction)) in self.generer_successeur(plateau_courant):
                cle_suivant = str(plateau_suivant)
                if cle_suivant not in deja_visite:
                    file.enqueue((plateau_suivant, chemin + [(type_vehicule,direction)]))
        return [] 
        
        
        
        
    