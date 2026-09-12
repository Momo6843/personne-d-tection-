# Person Tracker - Détection et suivi de personnes

Application Streamlit qui détecte des personnes sur une image (upload ou webcam) avec un modèle YOLOv8, affiche le résultat annoté et garde un historique des détections consultable depuis une page admin.

## Fonctionnalités

- Upload d'une image ou capture webcam
- Détection des personnes avec YOLOv8 (modèle yolov8n.pt)
- Image annotée avec un cadre et un numéro par personne détectée
- Historique des détections enregistré dans data/logs.csv
- Page admin protégée par identifiants pour consulter les statistiques et corriger le nombre de personnes détectées

## Structure du projet

```
detection_de_personnes/
├── app.py                    Page principale (upload / webcam + détection)
├── model_utils.py            Chargement du modèle, détection, logs
├── auth_config.py            Identifiants et vérification de connexion admin
├── pages/
│   └── admin_monitoring.py   Page admin (monitoring + feedback)
├── data/
│   ├── images/                Images annotées générées
│   └── logs.csv                Historique des détections
├── yolov8n.pt                  Poids du modèle YOLOv8
└── requirements.txt
```

## Prérequis

- Python 3.9 ou plus
- pip

## Installation

```bash
git clone https://github.com/Momo6843/personne-d-tection-.git
cd personne-d-tection-

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

## Lancer l'application

```bash
streamlit run app.py
```

L'application s'ouvre dans le navigateur, par défaut sur http://localhost:8501.

### Utilisation

1. Choisir le mode Upload (image jpg/jpeg/png) ou Webcam.
2. Fournir une image, la détection se lance automatiquement.
3. Le nombre de personnes détectées et l'image annotée s'affichent.

### Espace admin

Depuis le menu Streamlit, ouvrir la page admin_monitoring et se connecter avec les identifiants définis dans auth_config.py (admin / admin123 par défaut).

Ces identifiants sont en clair dans le code, à changer avant tout déploiement public.

## Modèle utilisé

Le projet utilise Ultralytics YOLOv8 (yolov8n.pt, version nano) et ne garde que les détections de la classe "person" (classe 0 du dataset COCO).

## Logs

Chaque détection est enregistrée dans data/logs.csv avec les colonnes suivantes :

- id : identifiant de la détection
- timestamp : date et heure
- num_people : nombre de personnes détectées
- feedback : correct / incorrect, renseigné depuis l'admin
- correct_num_people : nombre réel en cas de correction
- image_path : chemin de l'image annotée

Les images annotées sont stockées dans data/images/.

## Stack technique

- Streamlit
- Ultralytics YOLOv8
- OpenCV
- Pandas

## Limitations connues

- Authentification admin en dur, non sécurisée pour la production
- Traitement image par image, pas de suivi vidéo temps réel
- Les images annotées s'accumulent dans data/images/ sans nettoyage automatique
