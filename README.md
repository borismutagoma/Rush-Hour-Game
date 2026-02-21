# Journal de développement

## Session du Mardi 18/03/2025
J'ai configuré mon dépôt Git afin de créer mon projet sur GitHub.

## Session du Mercredi 19/03/2025
J'ai travaillé sur l'initialisation de mes classes pour la grille et les voitures.

## Session personnelle
J'ai travaillé sur la fonction qui place les voitures selon les différentes configurations définies.

## Session du Jeudi 27/03
J'ai travaillé sur le chargement du niveau 1 et corrigé les bugs de chevauchement.

## Session du Jeudi 03/04
J'ai travaillé sur le mouvement des véhicules.  
Je vérifie si un mouvement est possible, c’est-à-dire si la case suivante est vide.  
Pour avancer ou reculer verticalement :  
- Si le mouvement est **vers le haut (up)**, je vérifie que la case à la tête du véhicule est vide.  
- Si le mouvement est **vers le bas (down)**, je vérifie que la case à la queue est vide.  

De même pour les mouvements **horizontaux**.  
Une solution trouvée pour le mouvement des véhicules :  
- Effacer les anciennes cases (les marquer avec 0),  
- Puis marquer les nouvelles cases avec la nouvelle position du véhicule.

## Session du Samedi 05/04
J'ai travaillé sur l'interface utilisateur du jeu.  
J'ai vérifié que les mouvements s'effectuent correctement, ainsi que la détection de la victoire.

## Travail du 06/04 au 12/04
J'ai pas pue faire des commits chaque jour, Voici ce que je fais pour le Solveur. 
# Raisonnement pour le Solveur

## Fonctions développées

- **Fonction pour trouver toutes les voitures**  
  Permet d’itérer sur toutes les voitures présentes sur la grille, utile pour les mouvements automatiques.

- **Fonction pour trouver une voiture spécifique**  
  Sert à identifier une voiture précise, notamment pour la sélectionner et la déplacer.

- **Fonction de copie d'une voiture**  
  Permet de dupliquer une voiture afin de l’insérer dans une copie de la grille sans modifier l'originale.

- **Fonction pour générer l’état du plateau après un mouvement**  
  Génère une nouvelle grille après qu’un mouvement (haut, bas, gauche, droite) a été effectué.

- **Fonction d’affichage de la grille**  
  Affiche visuellement la grille dans la console ou l’interface choisie.

- **Fonction pour copier une grille**  
  Crée une nouvelle instance indépendante du plateau pour y enregistrer les mouvements effectués.  
  Important : il faut créer une nouvelle grille indépendante afin d’éviter les problèmes de mutualisation de références (aliasing).

## Algorithme de recherche
- **Implémentation de l'algorithme BFS (Parcours largeur)**  
  Mise en place d’un parcours en largeur pour explorer les différents états possibles du plateau.  
  Si aucun chemin vers la solution n’est trouvé, on retourne une liste vide.

## Pourquoi utiliser BFS pour résoudre ce problème ?

- La simplicité d’implémentation rend BFS particulièrement adapté.
- BFS garantit de trouver la solution la plus courte. En effet, lorsqu’un nœud est exploré pour la première
fois par BFS, c’est toujours via le chemin le plus court.

## Comment Jouer
- Lancez le fichier `main.py` et choisissez la configuration que vous souhaitez résoudre.
- Si vous voulez une solution automatique, tapez `Y`.
- Sinon, vous pouvez résoudre la configuration vous-même si possible. Pour les mouvements, vous devez taper la lettre représentant la voiture que vous souhaitez déplacer, puis indiquer la direction. 
