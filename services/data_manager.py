from tinydb import TinyDB


class DataManager:
    """Gère la persistence des données avec TinyDB."""

    def __init__(self, chemin_db: str = "db.json"):
        self.db = TinyDB(chemin_db)
        self.table_joueurs = self.db.table("joueurs")
        self.table_tournois = self.db.table("tournois")

    # --- SAUVEGARDE DES JOUEURS ---
    def sauvegarder_joueurs(self, joueurs):
        self.table_joueurs.truncate()
        joueurs_serialises = [
            {
                "nom": j.nom,
                "prenom": j.prenom,
                "date_naissance": j.date_naissance,
                "sexe": j.sexe,
                "classement": j.classement,
            }
            for j in joueurs
        ]
        self.table_joueurs.insert_multiple(joueurs_serialises)

    # --- CHARGEMENT DES JOUEURS ---
    def charger_joueurs(self):
        data = self.table_joueurs.all()
        from models.player import Player
        joueurs = []
        for row in data:
            if "nom" in row:  # schéma français
                joueurs.append(
                    Player(
                        row.get("nom"),
                        row.get("prenom"),
                        row.get("date_naissance"),
                        row.get("sexe"),
                        row.get("classement"),
                    )
                )
            elif "last_name" in row:  # ancien schéma anglais
                joueurs.append(
                    Player(
                        row.get("last_name"),
                        row.get("first_name"),
                        row.get("birth_date"),
                        row.get("sex"),
                        row.get("ranking"),
                    )
                )
        return joueurs

    # --- SAUVEGARDE DES TOURNOIS ---
    def sauvegarder_tournois(self, tournois):
        self.table_tournois.truncate()
        tournois_serialises = [
            {
                "nom": t.nom,
                "lieu": t.lieu,
                "date": t.date,
                "controle_temps": t.controle_temps,
                "description": t.description,
                "nb_tours": t.nb_tours,
            }
            for t in tournois
        ]
        self.table_tournois.insert_multiple(tournois_serialises)

    # --- CHARGEMENT DES TOURNOIS ---
    def charger_tournois(self):
        data = self.table_tournois.all()
        from models.tournament import Tournament
        tournois = []
        for row in data:
            if "nom" in row:  # schéma français
                tournois.append(
                    Tournament(
                        row.get("nom"),
                        row.get("lieu"),
                        row.get("date"),
                        row.get("controle_temps"),
                        row.get("description"),
                        row.get("nb_tours", 4),
                    )
                )
            elif "name" in row:  # ancien schéma anglais
                tournois.append(
                    Tournament(
                        row.get("name"),
                        row.get("location"),
                        row.get("date"),
                        row.get("time_control"),
                        row.get("description"),
                        row.get("rounds_count", 4),
                    )
                )
        return tournois
