# Tournoi d'Échecs

Application de gestion de tournois d'échecs développée en Python avec architecture MVC.

## 🚀 Installation

```bash
pip install -r requirements.txt
```

## ▶️ Lancement

```bash
python main.py
```

## 📋 Fonctionnalités

- **Créer un tournoi** : Nom, lieu, date, contrôle du temps
- **Ajouter des joueurs** : 8 joueurs maximum par tournoi
- **Lancer un tour** : Génération automatique des paires
- **Saisir les résultats** : Scores des matchs
- **Sauvegarder/Charger** : Persistance des données

## 🎮 Utilisation

1. **Créer un tournoi** : Saisir les informations du tournoi
2. **Ajouter 8 joueurs** : Nom, prénom, date de naissance, sexe, classement
3. **Lancer le premier tour** : L'appli génère automatiquement les paires
4. **Saisir les résultats** : Entrer les scores (0, 0.5, ou 1)
5. **Sauvegarder** : Conserver les données en base

## 📁 Structure

```
├── main.py                    # Point d'entrée
├── controllers/              # Logique métier
├── models/                   # Données (Joueurs, Tournois, Matchs)
├── views/                    # Interface utilisateur
├── services/                 # Gestion des données
└── db.json                   # Base de données
```

## 🏗️ Architecture MVC

- **Models** : Joueurs, Tournois, Matchs, Tours
- **Views** : Menus et saisie utilisateur
- **Controllers** : Orchestration et logique métier
- **Services** : Persistance des données

## 📊 Données

Les données sont sauvegardées dans `db.json` avec TinyDB.
