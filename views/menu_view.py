class MenuView:
    """Vue pour l'affichage des menus et la saisie utilisateur."""

    def afficher_menu_principal(self):
        """Affiche le menu principal."""
        print("\n======== GESTION DE TOURNOI D'ÉCHECS ========")
        print("1. Créer un tournoi")
        print("2. Ajouter un joueur")
        print("3. Lancer un tour (si 8 joueurs dans le tournoi)")
        print("4. Voir les rapports")
        print("5. Sauvegarder / Charger")
        print("0. Quitter")

    def afficher_menu_sauvegarde(self):
        """Affiche le menu de sauvegarde/chargement."""
        print("\n1. Sauvegarder joueurs")
        print("2. Charger joueurs")
        print("3. Sauvegarder tournois")
        print("4. Charger tournois")

    def afficher_rapports(self, joueurs, tournois):
        """Affiche les rapports."""
        print("\n====== RAPPORTS ======")
        print(f"Joueurs en mémoire: {len(joueurs)}")
        for j in joueurs:
            print(f"- {j}")
        print(f"Tournois en mémoire: {len(tournois)}")
        for t in tournois:
            print(f"- {t}")

    def afficher_creation_tournoi(self):
        """Affiche le formulaire de création de tournoi."""
        print("\n======= CRÉATION D'UN NOUVEAU TOURNOI =======")

    def afficher_ajout_joueur(self):
        """Affiche le formulaire d'ajout de joueur."""
        print("\n====== AJOUT D'UN NOUVEAU JOUEUR =======")

    def afficher_lancement_tour(self):
        """Affiche le lancement d'un tour."""
        print("\n====== LANCEMENT DU PREMIER TOUR ======")

    def afficher_saisie_resultats(self):
        """Affiche la saisie des résultats."""
        print("\nSaisie des résultats :")

    def afficher_message(self, message):
        """Affiche un message."""
        print(message)

    def saisir_choix(self, prompt="Choisissez une option : "):
        """Saisit un choix utilisateur."""
        return input(prompt)

    def saisir_nom_tournoi(self):
        """Saisit le nom du tournoi."""
        return input("Nom du tournoi : ")

    def saisir_lieu_tournoi(self):
        """Saisit le lieu du tournoi."""
        return input("Lieu : ")

    def saisir_date_tournoi(self):
        """Saisit la date du tournoi."""
        return input("Date (JJ/MM/AAAA) : ")

    def saisir_controle_temps(self):
        """Saisit le contrôle du temps."""
        return input("Contrôle du temps (bullet / blitz / rapide) : ")

    def saisir_description_tournoi(self):
        """Saisit la description du tournoi."""
        return input("Description : ")

    def saisir_nom_joueur(self):
        """Saisit le nom du joueur."""
        return input("Nom de famille : ")

    def saisir_prenom_joueur(self):
        """Saisit le prénom du joueur."""
        return input("Prénom : ")

    def saisir_date_naissance(self):
        """Saisit la date de naissance."""
        return input("Date de naissance (JJ/MM/AAAA) : ")

    def saisir_sexe(self):
        """Saisit le sexe."""
        return input("Sexe (M/F) : ")

    def saisir_classement(self):
        """Saisit le classement."""
        return input("Classement (nombre positif) : ")

    def saisir_score(self, joueur_nom):
        """Saisit le score d'un joueur."""
        return float(input(f"Score de {joueur_nom} : "))

    def afficher_match(self, joueur1, joueur2):
        """Affiche un match."""
        print(f"{joueur1.prenom} {joueur1.nom} vs {joueur2.prenom} {joueur2.nom}")
