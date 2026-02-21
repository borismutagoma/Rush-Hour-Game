class Voiture:
    """ Class pour les vehicules

    Exemple(s) :
    $$$ 
    """
    def __init__(self,type_voiture:str, position :tuple[int,int],orientation : str)->None:
        """ initialise les attributs

        Précondition :
        Exemple(s) :
        $$$
        """
        
        
        self.type_voiture = type_voiture
        self.position = position
        self.orientation = orientation
        self.taille = voiture_taille_dico.get(self.type_voiture,None)
        
        assert orientation in ("H","V") #H pour horizentale et V pour verticale
        
    
    def __repr__(self)->str:
        """ renvoie une represention de la voiture

        Précondition :
        Exemple(s) :
        $$$
        """
        return self.type_voiture
    
    def __eq__(self,autre:"Voiture")->bool:
        """ renvoie True ssi deux voitures sont egaux

        Précondition :
        Exemple(s) :
        $$$
        """
        if isinstance(autre,Voiture):
            return(self.type_voiture == autre.type_voiture) and (self.orientation == autre.orientation) and (self.position == autre.position) and (self.taille == autre.taille)
        else:
            return False
           


voiture_taille_dico = {'X': 2,'Z': 2,'A': 2,'B': 2,'C': 2,'D': 2,'E': 2,'F': 2,'G': 2,'H': 2,'I': 2,'J': 2,'K': 2,'O': 3,'P': 3,'Q': 3,'R': 3}
