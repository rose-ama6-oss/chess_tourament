from models.match import Match


class PairController:

    def generer_paires_premier_tour(self, joueurs):

        if len(joueurs) != 8:
            print("Il faut exactement 8 joueurs pour lancer le tournoi.")
            return []

        joueurs_tries = sorted(
            joueurs,
            key=lambda j: j.classement,
            reverse=True)

        haut = joueurs_tries[:4]
        bas = joueurs_tries[4:]

        paires = []
        for i in range(4):
            match = Match(haut[i], bas[i])
            paires.append(match)

        return paires
