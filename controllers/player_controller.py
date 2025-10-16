from models.player import Player
from services.data_manager import DataManager


class PlayerController:

    def __init__(self):
        self.joueurs = []
        self.db = DataManager()

    def ajouter_joueur(self, nom, prenom, date_naissance, sexe, classement):
        """Ajoute un nouveau joueur à la liste."""
        joueur = Player(nom, prenom, date_naissance, sexe, int(classement))
        self.joueurs.append(joueur)
        return joueur

    def sauvegarder_joueurs(self):
        """Sauvegarde les joueurs en base de données."""
        self.db.sauvegarder_joueurs(self.joueurs)
        return True

    def charger_joueurs(self):
        """Charge les joueurs depuis la base de données."""
        self.joueurs = self.db.charger_joueurs()
        return self.joueurs

    def get_joueurs(self):
        """Retourne la liste des joueurs."""
        return self.joueurs

    def get_joueur_count(self):
        """Retourne le nombre de joueurs."""
        return len(self.joueurs)
