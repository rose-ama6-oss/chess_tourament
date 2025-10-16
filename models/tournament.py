class Tournament:

    def __init__(
            self,
            nom,
            lieu,
            date,
            controle_temps,
            description,
            nb_tours=4):
        self.nom = nom
        self.lieu = lieu
        self.date = date
        self.controle_temps = controle_temps
        self.description = description
        self.nb_tours = nb_tours
        self.joueurs = []
        self.liste_tours = []

    def __str__(self):
        return f"Tournoi {self.nom} à {self.lieu} ({self.controle_temps})"
