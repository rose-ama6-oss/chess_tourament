from models.tournament import Tournament
from services.data_manager import DataManager
from controllers.pair_controller import PairController
from models.round import Round


class TournamentController:

    def __init__(self):
        self.tournois = []
        self.db = DataManager()

    def creer_tournoi(self, nom, lieu, date, controle_temps, description):
        """Crée un nouveau tournoi."""
        tournoi = Tournament(nom, lieu, date, controle_temps, description)
        self.tournois.append(tournoi)
        return tournoi

    def sauvegarder_tournois(self):
        """Sauvegarde les tournois en base de données."""
        self.db.sauvegarder_tournois(self.tournois)
        return True

    def charger_tournois(self):
        """Charge les tournois depuis la base de données."""
        self.tournois = self.db.charger_tournois()
        return self.tournois

    def get_tournois(self):
        """Retourne la liste des tournois."""
        return self.tournois

    def get_tournoi_count(self):
        """Retourne le nombre de tournois."""
        return len(self.tournois)

    def get_dernier_tournoi(self):
        """Retourne le dernier tournoi créé."""
        if self.tournois:
            return self.tournois[-1]
        return None

    def ajouter_joueur_au_tournoi(self, tournoi, joueur):
        """Ajoute un joueur à un tournoi."""
        if len(tournoi.joueurs) < 8:
            tournoi.joueurs.append(joueur)
            return True
        return False

    def lancer_tour(self, tournoi: Tournament, matchs_resultats):
        """Lance un tour pour un tournoi donné avec les résultats des matchs."""
        if len(tournoi.joueurs) != 8:
            return False, "Le tournoi doit contenir exactement 8 joueurs."

        pair_controller = PairController()
        matchs = pair_controller.generer_paires_premier_tour(tournoi.joueurs)

        # Appliquer les résultats
        for i, (score1, score2) in enumerate(matchs_resultats):
            if i < len(matchs):
                matchs[i].score1 = score1
                matchs[i].score2 = score2

        tour = Round("Tour 1")
        tour.liste_matchs = matchs
        tournoi.liste_tours.append(tour)

        return True, "Premier tour terminé et ajouté au tournoi."
