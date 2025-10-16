from controllers.player_controller import PlayerController
from controllers.tournament_controller import TournamentController


class MainController:
    """Contrôleur principal qui gère la logique de navigation et orchestre les autres contrôleurs."""  # noqa: E501

    def __init__(self):
        self.player_controller = PlayerController()
        self.tournament_controller = TournamentController()

    def afficher_menu_principal(self):
        """Affiche le menu principal et gère la navigation."""
        while True:
            print("\n======== GESTION DE TOURNOI D'ÉCHECS ========")
            print("1. Créer un tournoi")
            print("2. Ajouter un joueur")
            print("3. Ajouter un joueur au tournoi")
            print("4. Lancer un tour (si 8 joueurs dans le tournoi)")
            print("5. Voir les rapports")
            print("6. Sauvegarder / Charger")
            print("0. Quitter")

            choix = input("Choisissez une option : ")

            if choix == "1":
                self._creer_tournoi()
            elif choix == "2":
                self._ajouter_joueur()
            elif choix == "3":
                self._ajouter_joueur_au_tournoi()
            elif choix == "4":
                self._lancer_tour()
            elif choix == "5":
                self._afficher_rapports()
            elif choix == "6":
                self._menu_sauvegarde_chargement()
            elif choix == "0":
                print("Au revoir !")
                break
            else:
                print("Option non valide, veuillez réessayer.")

    def _creer_tournoi(self):
        """Gère la création d'un tournoi."""
        print("\n======= CRÉATION D'UN NOUVEAU TOURNOI =======")
        nom = input("Nom du tournoi : ")
        lieu = input("Lieu : ")
        date = input("Date (JJ/MM/AAAA) : ")
        controle_temps = input(
            "Contrôle du temps (bullet / blitz / rapide) : ")
        description = input("Description : ")

        self.tournament_controller.creer_tournoi(
            nom, lieu, date, controle_temps, description
        )
        print(f"Tournoi '{nom}' créé avec succès !")

    def _ajouter_joueur(self):
        """Gère l'ajout d'un joueur."""
        print("\n====== AJOUT D'UN NOUVEAU JOUEUR =======")
        nom = input("Nom de famille : ")
        prenom = input("Prénom : ")
        date_naissance = input("Date de naissance (JJ/MM/AAAA) : ")
        sexe = input("Sexe (M/F) : ")
        classement = input("Classement (nombre positif) : ")

        self.player_controller.ajouter_joueur(
            nom, prenom, date_naissance, sexe, classement
        )
        print(f"Joueur {prenom} {nom} ajouté avec succès !")

    def _ajouter_joueur_au_tournoi(self):
        """Gère l'ajout d'un joueur au tournoi."""
        if not self._verifier_preconditions_tournoi():
            return

        tournoi = self.tournament_controller.get_dernier_tournoi()
        joueurs_disponibles = self._obtenir_joueurs_disponibles(tournoi)

        if not joueurs_disponibles:
            return

        self._afficher_joueurs_disponibles(joueurs_disponibles)
        self._selectionner_et_ajouter_joueur(tournoi, joueurs_disponibles)

    def _verifier_preconditions_tournoi(self):
        """Vérifie les préconditions pour ajouter un joueur au tournoi."""
        if not self.tournament_controller.tournois:
            print("Aucun tournoi n'a encore été créé.")
            return False

        if not self.player_controller.joueurs:
            print("Aucun joueur n'a encore été ajouté.")
            return False

        tournoi = self.tournament_controller.get_dernier_tournoi()
        if len(tournoi.joueurs) >= 8:
            print("Le tournoi a déjà 8 joueurs (maximum).")
            return False

        return True

    def _obtenir_joueurs_disponibles(self, tournoi):
        """Obtient la liste des joueurs disponibles pour le tournoi."""
        joueurs_disponibles = []
        for joueur in self.player_controller.joueurs:
            if joueur not in tournoi.joueurs:
                joueurs_disponibles.append(joueur)
        return joueurs_disponibles

    def _afficher_joueurs_disponibles(self, joueurs_disponibles):
        """Affiche la liste des joueurs disponibles."""
        print("\n====== AJOUT D'UN JOUEUR AU TOURNOI ======")
        print("Joueurs disponibles :")
        for i, joueur in enumerate(joueurs_disponibles, 1):
            print(f"{i}. {joueur}")

    def _selectionner_et_ajouter_joueur(self, tournoi, joueurs_disponibles):
        """Gère la sélection et l'ajout du joueur au tournoi."""
        if not joueurs_disponibles:
            print("Tous les joueurs sont déjà dans le tournoi.")
            return

        try:
            choix = int(
                input(f"Choisissez un joueur (1-{len(joueurs_disponibles)}) : "))
            if 1 <= choix <= len(joueurs_disponibles):
                joueur_selectionne = joueurs_disponibles[choix - 1]
                success = self.tournament_controller.ajouter_joueur_au_tournoi(
                    tournoi, joueur_selectionne
                )
                if success:
                    print(
                        f"Joueur {joueur_selectionne.prenom} {joueur_selectionne.nom} ajouté au tournoi !")
                    print(
                        f"Joueurs dans le tournoi : {len(tournoi.joueurs)}/8")
                else:
                    print("Erreur lors de l'ajout du joueur.")
            else:
                print("Choix invalide.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")

    def _lancer_tour(self):
        """Gère le lancement d'un tour."""
        if not self.tournament_controller.tournois:
            print("Aucun tournoi n'a encore été créé.")
            return

        tournoi = self.tournament_controller.get_dernier_tournoi()
        if len(tournoi.joueurs) != 8:
            print(
                f"Le tournoi doit contenir exactement 8 joueurs. Actuellement : {len(tournoi.joueurs)}/8")
            if tournoi.joueurs:
                print("Joueurs dans le tournoi :")
                for i, joueur in enumerate(tournoi.joueurs, 1):
                    print(f"  {i}. {joueur}")
            return

        print("\n====== LANCEMENT DU PREMIER TOUR ======")
        # Récupérer les matchs générés
        from controllers.pair_controller import PairController
        pair_controller = PairController()
        matchs = pair_controller.generer_paires_premier_tour(tournoi.joueurs)

        print("\nSaisie des résultats :")
        matchs_resultats = []
        for match in matchs:
            print(
                f"{match.joueur1.prenom} {match.joueur1.nom} vs "
                f"{match.joueur2.prenom} {match.joueur2.nom}"
            )
            try:
                score1 = float(input(f"Score de {match.joueur1.prenom} : "))
                score2 = float(input(f"Score de {match.joueur2.prenom} : "))
                matchs_resultats.append((score1, score2))
            except ValueError:
                print(
                    "Entrée invalide. Les scores doivent être des nombres "
                    "(0, 0.5 ou 1)."
                )
                return

        success, message = self.tournament_controller.lancer_tour(
            tournoi, matchs_resultats
        )
        print(f"\n{message}")

    def _afficher_rapports(self):
        """Affiche les rapports."""
        print("\n====== RAPPORTS ======")
        print(
            f"Joueurs en mémoire: {self.player_controller.get_joueur_count()}"
        )
        for j in self.player_controller.get_joueurs():
            print(f"- {j}")
        print(
            f"Tournois en mémoire: {self.tournament_controller.get_tournoi_count()}"
        )
        for t in self.tournament_controller.get_tournois():
            print(f"- {t}")
            print(f"  Joueurs dans le tournoi: {len(t.joueurs)}/8")
            if t.joueurs:
                for i, joueur in enumerate(t.joueurs, 1):
                    print(f"    {i}. {joueur}")
            print()

    def _menu_sauvegarde_chargement(self):
        """Gère le menu de sauvegarde/chargement."""
        print("\n1. Sauvegarder joueurs")
        print("2. Charger joueurs")
        print("3. Sauvegarder tournois")
        print("4. Charger tournois")
        sub = input("Choix: ")
        if sub == "1":
            self.player_controller.sauvegarder_joueurs()
            print("Joueurs sauvegardés avec succès !")
        elif sub == "2":
            self.player_controller.charger_joueurs()
            print(
                f"{self.player_controller.get_joueur_count()} joueur(s) "
                f"chargé(s) depuis la base."
            )
        elif sub == "3":
            self.tournament_controller.sauvegarder_tournois()
            print("Tournois sauvegardés avec succès !")
        elif sub == "4":
            self.tournament_controller.charger_tournois()
            print(
                f"{self.tournament_controller.get_tournoi_count()} tournoi(s) "
                f"chargé(s) depuis la base."
            )
        else:
            print("Option non valide.")
