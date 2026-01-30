# Système de Gestion de Réservations d'Espaces

## 👤 Auteurs

**Mathis BRUEL** - Étudiant

**Teddy BARRAUD** - Étudiant

Application de gestion et d'analyse des réservations d'espaces partagés (salles de réunion, bureaux temporaires, espaces événementiels) avec tableau de bord statistique en temps réel.

## 🤖 Contributions de l'IA

Ce projet a bénéficié de l'assistance d'une intelligence artificielle pour accélérer le développement de certaines parties :

### Interface utilisateur (Views)
**Toutes les vues ont été générées par IA** pour garantir une interface moderne et cohérente :
- **`views/home_view.py`** : Tableau de bord avec statistiques et graphiques interactifs
- **`views/espace_view.py`** : Interface de gestion des espaces avec pagination, tri et recherche
- **`views/client_view.py`** : Interface de gestion des clients avec CRUD complet
- **`views/view.py`** : Vue principale avec sidebar de navigation

**Caractéristiques générées :**
- Design system cohérent (palette de couleurs, typographie)
- Composants réutilisables (`StatCard`)
- Gestion de la pagination et du tri
- Formulaires de création/édition avec validation
- Graphiques interactifs avec tooltips
- Interface responsive avec scrollbars

### Base de données
**Corrections et améliorations apportées par l'IA :**
- Fix des contraintes de clés étrangères dans `migration/init_tables.sql`
- Optimisation des requêtes SQL pour les statistiques
- Correction des types de données (DATETIME, DECIMAL)
- Ajout de colonnes manquantes (ex: `created_at`, `price_per_hour`)

### Données de test
**`migration/init_datas.sql` généré par IA** :
- Génération de données réalistes et cohérentes
- Respect des contraintes référentielles
- Variété de scénarios pour tester les statistiques
- Dates réparties sur plusieurs mois pour les graphiques

### Note
Les **modèles**, **DAO**, **contrôleurs** et la **logique métier** ont été développés manuellement par les auteurs, garantissant une compréhension complète de l'architecture et des requêtes SQL.

## 🚀 Démarrage rapide

### Prérequis

- **Python 3.x** (recommandé : Python 3.8+)
- **SQLite3** (inclus avec Python)

### Installation

```bash
# Cloner le dépôt (si applicable)
git clone <url-du-depot>
cd Projet

# Aucune dépendance externe à installer (bibliothèques standard uniquement)
```

### Lancement

```bash
# Exécuter l'application
python main.py
```

L'application initialise automatiquement la base de données (`data.db`) et charge les données de test si nécessaire.

## 📁 Structure du projet

```
Projet/
├── main.py                      # Point d'entrée de l'application
├── database.py                  # Gestion de la connexion SQLite (Singleton)
├── data.db                      # Base de données SQLite
├── controllers/                 # Couche contrôleur (MVC)
│   ├── controller.py           # Contrôleur principal (logique métier)
│   └── __init__.py
├── views/                       # Couche présentation (MVC) - Généré par IA
│   ├── view.py                 # Vue principale (fenêtre Tkinter)
│   ├── home_view.py            # Vue du tableau de bord avec statistiques
│   ├── espace_view.py          # Vue de gestion des espaces (CRUD)
│   ├── client_view.py          # Vue de gestion des clients (CRUD)
│   └── __init__.py
├── models/                      # Couche modèle (MVC)
│   ├── reservation.py          # Modèle Reservation
│   ├── client.py               # Modèle Client
│   ├── espace.py               # Modèle Espace
│   ├── espace_type.py          # Modèle Type d'espace
│   ├── payment_type.py         # Modèle Type de paiement
│   ├── reservation_status.py   # Modèle Statut de réservation
│   └── __init__.py
├── dao/                        # Data Access Object (Pattern DAO)
│   ├── stats_dao.py            # Accès aux statistiques
│   ├── reservation_dao.py      # Accès aux réservations
│   ├── client_dao.py           # Accès aux clients
│   ├── espace_dao.py           # Accès aux espaces
│   └── __init__.py
└── migration/                  # Scripts de migration SQL
    ├── init_tables.sql         # Création des tables
    └── init_datas.sql          # Données de test
```

## 🎯 Fonctionnalités

### Tableau de bord statistique
- **Taux de remplissage** : Pourcentage d'espaces actuellement occupés
- **Réservations du jour** : Nombre de réservations prévues aujourd'hui
- **Réservations à venir** : Nombre de réservations futures
- **Salles occupées/libres** : État actuel des espaces
- **Durée moyenne** : Temps moyen des réservations
- **Graphique d'occupation** : Visualisation mensuelle avec filtres par mois/année

### Gestion des données
- **CRUD complet** : Création, lecture, mise à jour, suppression des entités
  - Interface de gestion des espaces avec pagination et tri
  - Interface de gestion des clients avec recherche
- **Requêtes agrégées** : Calculs statistiques complexes
- **Gestion des dates** : Manipulation des timestamps pour les réservations

## 🏗️ Architecture

### Pattern MVC (Model-View-Controller)

L'application suit une architecture MVC stricte pour séparer les responsabilités :

#### **Model** (`models/`)
Représente les entités métier du domaine :
- `Reservation` : Réservation d'un espace par un client
- `Client` : Informations client
- `Espace` : Espace réservable (salle, bureau, etc.)
- `EspaceType` : Catégorie d'espace (réunion, événementiel, etc.)

#### **View** (`views/`) - Généré par IA
Interface utilisateur graphique avec Tkinter :
- `View` : Fenêtre principale avec sidebar de navigation
- `HomeView` : Tableau de bord avec statistiques et graphiques interactifs
- `EspaceView` : Interface de gestion des espaces (CRUD, pagination, tri, recherche)
- `ClientView` : Interface de gestion des clients (CRUD, pagination, tri)
- Composants réutilisables : `StatCard` pour l'affichage des métriques

#### **Controller** (`controllers/`)
Orchestre la logique métier et coordonne Model ↔ View :
- `Controller` : Gère les interactions entre la vue et les DAO
- Méthodes de chargement et mise à jour des statistiques
- Liaison bidirectionnelle avec la vue

### Pattern DAO (Data Access Object)

Séparation de l'accès aux données dans la couche `dao/` :
- **Abstraction** : Les contrôleurs n'accèdent pas directement à la base
- **Réutilisabilité** : Méthodes d'accès centralisées
- **Maintenabilité** : Modifications SQL isolées dans les DAO

Exemple : `StatsDAO` expose des méthodes métier (`taux_remplissage()`, `reservation_aujourdhui()`) plutôt que des requêtes SQL brutes.

### Gestion de la base de données

#### Singleton pour la connexion (`database.py`)
- **Une seule connexion** partagée dans toute l'application
- **Lazy initialization** : Création à la première utilisation
- **Row factory** : Accès aux colonnes par nom (`row['nom']`)

#### Système de migrations (`migration/`)
- **`init_tables.sql`** : Création du schéma (tables, contraintes, clés étrangères)
- **`init_datas.sql`** : Données de test pour le développement
- **Exécution automatique** : `Database.setup()` lit et exécute les scripts au démarrage

## 🔍 Choix techniques

### Base de données : SQLite

**Pourquoi SQLite ?**
- ✅ **Léger** : Aucune installation serveur requise
- ✅ **Portable** : Fichier unique (`data.db`) facilement déplaçable
- ✅ **Suffisant** : Parfait pour une application locale mono-utilisateur
- ✅ **Standard SQL** : Compatible avec les concepts pédagogiques (jointures, agrégats)

**Limitations acceptées :**
- Pas de concurrence multi-utilisateurs simultanés
- Pas de gestion avancée des transactions distribuées

### Interface graphique : Tkinter

**Pourquoi Tkinter ?**
- ✅ **Standard Python** : Aucune dépendance externe
- ✅ **Multi-plateforme** : Windows, Linux, macOS
- ✅ **Rapide à développer** : Pas de configuration complexe
- ✅ **Suffisant** : Pour une application desktop locale

**Design System :**
- Palette de couleurs cohérente (`COLORS` dict)
- Typographie standardisée (`FONTS` dict)
- Composants réutilisables (`StatCard`)
- Interface moderne avec sidebar et cartes statistiques

### Gestion des dates : SQLite DATETIME

**Stratégie :**
- Stockage au format ISO (`YYYY-MM-DD HH:MM:SS`)
- Utilisation des fonctions SQLite natives :
  - `datetime('now')` pour l'heure actuelle
  - `date()` pour extraire la date
  - `julianday()` pour calculer les durées en heures
  - `strftime()` pour filtrer par mois/année

**Exemple de requête :**
```sql
SELECT COUNT(*) FROM reservation
WHERE timestamp_start <= datetime('now') 
  AND timestamp_end >= datetime('now');
```

### Calculs statistiques

#### Taux de remplissage
```python
available_total, current_occupied = self.stats_dao.taux_remplissage()
fill_rate = (current_occupied / available_total) * 100
```

#### Durée moyenne
Utilisation de `julianday()` pour convertir en heures :
```sql
AVG((julianday(timestamp_end) - julianday(timestamp_start)) * 24)
```

#### Occupation mensuelle
- Récupération des réservations du mois via `strftime('%Y-%m', timestamp_start)`
- Traitement Python pour compter par jour (SQLite n'a pas `generate_series`)
- Génération d'un graphique avec Tkinter Canvas

## 📊 Exemples de requêtes SQL

### Réservations actives
```sql
SELECT COUNT(*) FROM reservation
WHERE timestamp_start <= datetime('now') 
  AND timestamp_end >= datetime('now');
```

### Salles occupées (avec jointure)
```sql
SELECT COUNT(DISTINCT espace.id) FROM reservation
JOIN espace ON reservation.espace_id = espace.id
WHERE reservation.timestamp_start <= datetime('now') 
  AND reservation.timestamp_end >= datetime('now');
```

### Salles libres (sous-requête)
```sql
SELECT COUNT(*) FROM espace
WHERE espace.id NOT IN (
    SELECT DISTINCT espace.id FROM reservation
    JOIN espace ON reservation.espace_id = espace.id
    WHERE reservation.timestamp_start <= datetime('now') 
      AND reservation.timestamp_end >= datetime('now')
);
```

## 🛠️ Technologies utilisées

- **Langage** : Python 3.x
- **Base de données** : SQLite3
- **Interface graphique** : Tkinter (bibliothèque standard)
- **Architecture** : MVC + DAO
- **Gestion de données** : SQL pur (pas d'ORM)

## 🔧 Configuration

### Modifier la base de données

Le nom de la base est défini dans `database.py` :
```python
DB_NAME = "data.db"
```

### Personnaliser les statistiques

Les méthodes statistiques sont dans `dao/stats_dao.py`. Pour ajouter une nouvelle métrique :
1. Créer une méthode dans `StatsDAO`
2. Appeler cette méthode dans `Controller.update_stats_for_date()`
3. Ajouter l'affichage dans `HomeView.update_stats()`

### Modifier le design

Les couleurs et polices sont centralisées dans `views/home_view.py` :
```python
COLORS = {
    "bg": "#F5F7FA",
    "accent": "#4C51BF",
    # ...
}
```

## ⚠️ Limitations connues

- **SQLite** : Pas de gestion multi-utilisateurs simultanés
- **Tkinter** : Interface basique, pas de framework moderne
- **Graphique** : Calcul simple par jour de début (pas de chevauchement complexe)
- **Pas de validation** : Les données ne sont pas validées côté client avant insertion
- **Pas de sauvegarde** : Aucun système de backup automatique

## 📝 Améliorations futures possibles

- Migration vers PostgreSQL pour la production
- Ajout d'un système d'authentification
- Export des statistiques en PDF/Excel
- Interface web avec Flask/Django
- Validation des données avec des formulaires
- Tests unitaires et d'intégration

---

**Projet réalisé dans le cadre d'études supérieures.**
