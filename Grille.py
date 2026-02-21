from Vehicules import Voiture
from Configuration import configs

class Plateau:
    """ initialise la grille de jeu

    Exemple(s) :
    $$$ 
    """
    def __init__(self,configuration:str)->None:
        """ initialise les attributs de la grille

        Précondition :
        Exemple(s) :
        $$$
        """
        self.configuration = configuration
        self.grille = [[0 for _ in range(6)] for _ in range(6)]
    
    def position_initiale_voitures(self)->None:
        """ postionne initiale des voitures dans la grille de jeu
        """
        liste_vehicules = configs.get(self.configuration,[])
        for (type_vehicule, position, orientation) in liste_vehicules:
            vehicle = Voiture(type_vehicule,position,orientation)
            (ligne,col) = vehicle.position
            if vehicle.orientation == "H":
                for offset in range(vehicle.taille):
                    assert (self.grille[ligne][col + offset] == 0)
                    self.grille[ligne][col + offset] = vehicle
            else:
                for offset in range(vehicle.taille):
                    assert (self.grille[ligne + offset][col] == 0) 
                    self.grille[ligne + offset][col] = vehicle
        
    
    
    def mouvement_possible(self,vehicle:"Voiture",direction:str)->bool:
        """ renvoie True ssi le deplacement d'une voiture est possible dans direction donner

        Précondition :
        Exemple(s) :
        $$$ J1 = Plateau("N1")
        $$$ J1.position_initiale_voitures()
        $$$ V1 = Voiture("O", (0, 5), "V")
        $$$ J1.move(V1,"up")
        False
        """
        ligne,col = vehicle.position
        taille = vehicle.taille
        if vehicle.orientation == "V":
            if direction == "up":
                if ligne > 0 and self.grille[ligne-1][col] == 0:
                    return True
            elif direction == "down":
                if (ligne + taille) < 6 and self.grille[ligne + taille][col] == 0:
                    return True
        else:
            if direction == "left":
                if col > 0 and self.grille[ligne][col - 1] == 0:
                    return True
            elif direction == "right":
                if (col + taille) < 6 and self.grille[ligne][col + taille] == 0:
                    return True
        return False
    
    def move(self,vehicle:'Voiture',direction:str)->None:
        """ effectue les mouvement d'une voiture sur le plateau

        Précondition :
        Exemple(s) :
        $$$
        """
        ligne,col = vehicle.position
        taille = vehicle.taille
        if self.mouvement_possible(vehicle,direction):
            if vehicle.orientation == "V":
                for offset in range(taille):
                    self.grille[ligne + offset][col] = 0
                if direction == "up":
                    vehicle.position = (ligne - 1 , col)
                else:
                    vehicle.position = (ligne + 1, col)
                
                ligne,col = vehicle.position
                for offset in range(taille):
                    self.grille[ligne + offset][col] = vehicle
            else:
                for offset in range(taille):
                    self.grille[ligne][col + offset] = 0
                if direction == "left":
                    vehicle.position = (ligne, col - 1)
                else:
                    vehicle.position = (ligne, col + 1)
                
                ligne,col = vehicle.position
                for offset in range(taille):
                    self.grille[ligne][col + offset] = vehicle
    
        else:
            #ne fait rien dans le cas ou on ne peut pas se deplacer
            pass
    
    def est_gagner(self,vehicle)->bool:
        """ renvoie True ssi la voiture Rouge est arrive a la sortie.

        Précondition :
        Exemple(s) :
        $$$
        """
        ligne,col = vehicle.position
        return col + vehicle.taille == 6
        
        
    def __str__(self):
        """ renvoie une representation en str de la grille pour faciliter la lecture.

        Précondition :
        Exemple(s) :
        $$$
        """
        lignes = []
        for l in range(6):
            col = []
            for c in range(6):
                case = self.grille[l][c]
                if case == 0:
                    col.append(".")
                else:
                    col.append(case.type_voiture)
            lignes.append("".join(col))
        return "\n".join(lignes)
    
    def affiche_grille(self)->None:
        """ affiche la grille de jeu
        """
        for ligne in self.grille:
            print(" ".join(str(case) if case!=0 else '.' for case in ligne))



# J1 = Plateau("N1")
# J1.position_initiale_voitures()
# V1 = Voiture("O", (0, 5), "V")
# J1.move(V1,"down")
# J1.affiche_grille()
        
        
