# FleetPulse 🚗

FleetPulse est une application web développée avec **Flask, SQLAlchemy, HTML, CSS et JavaScript**, simulant une plateforme de gestion de flotte de véhicules.

Ce projet a été conçu comme démonstration technique pour illustrer :

- Architecture backend Flask
- Utilisation d’un ORM (SQLAlchemy)
- Modélisation relationnelle (Vehicle ↔ Trip)
- Création d’API JSON
- Intégration frontend dynamique avec JavaScript
- Visualisation de données avec Chart.js

---

## 🎯 Objectif du projet

L'objectif de FleetPulse est de simuler un système simple permettant :

- La gestion de véhicules
- L’enregistrement de trajets (trips)
- Le calcul de métriques analytiques (distance totale)
- La visualisation graphique des données

Ce projet met l’accent sur la structure et la clarté du code plutôt que sur la complexité UI.

---

## 🏗 Architecture

### Backend
- **Flask**
- **Flask-SQLAlchemy**
- **SQLite** (développement)
- API REST JSON

### Frontend
- HTML (Jinja templates)
- CSS personnalisé
- JavaScript (fetch API)
- Chart.js pour les graphiques

---

## 🗂 Structure du projet

fleetlane_emploi/
├── app.py
├── db.py
├── models.py
├── requirements.txt
├── static/
│ ├── css/style.css
│ └── js/app.js
└── templates/
├── base.html
├── index.html
├── vehicles.html
└── vehicle_detail.html


---

## 🧱 Modèles de données

### Vehicle
- id (PK)
- plate_number (unique)
- make
- model
- year
- odometer_km

### Trip
- id (PK)
- vehicle_id (FK → Vehicle)
- trip_date
- distance_km
- fuel_cost

Relation :
Un véhicule peut avoir plusieurs trajets.

---

## 🔌 API Endpoints

GET    /vehicles
POST   /vehicles
GET    /vehicles/<id>
POST   /vehicles/<id>/edit
POST   /vehicles/<id>/delete

GET    /vehicles/<id>
POST   /vehicles/<id>/trips

GET /api/vehicle-distance

## Lancer le projet

### Installer les dépendances
`pip install -r requirements.txt`

### Lancer l'application
`python app.py`

### Accéder à l'application

`http://localhost:5000`