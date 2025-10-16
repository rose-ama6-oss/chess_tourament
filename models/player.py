class Player:

    def __init__(self, nom, prenom, date_naissance, sexe, classement):
        self.nom = nom
        self.prenom = prenom
        self.date_naissance = date_naissance
        self.sexe = sexe
        self.classement = classement

    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.classement})"
