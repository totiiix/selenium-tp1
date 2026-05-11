# TP1 — Contrôle d'accès et vérifications d'interface

Automatisation de tests Selenium en Python sur [the-internet.herokuapp.com](https://the-internet.herokuapp.com), avec le pattern **Page Object Model (POM)**.

## Scénarios couverts

| Partie | Page | Ce qui est testé |
|--------|------|-----------------|
| 1 | Login / Secure Area | Connexion, message de succès, bouton logout, déconnexion |
| 2 | Dropdown | Sélection Option 1 puis Option 2, assertions sur la valeur active |
| 3 | Add/Remove Elements | Ajout de 3 éléments, suppression partielle, suppression totale |

## Prérequis

- Python 3.9+
- Google Chrome + ChromeDriver compatible (dans le `PATH`)

## Installation

```bash
pip install -r requirements.txt
```

## Lancement

```bash
python main.py
```

Le script affiche chaque étape dans la console et écrit un log détaillé dans `tp1_results.log`.  
En cas d'échec, une capture d'écran est sauvegardée dans `screenshots/`.

## Structure

```
tp1/
├── pages/
│   ├── __init__.py            # exports publics du package
│   ├── login_page.py
│   ├── secure_area_page.py
│   ├── dropdown_page.py
│   └── add_remove_page.py
├── tests/
│   └── test_tp1.py            # fonctions de test (une par partie)
├── screenshots/               # captures en cas d'erreur (gitignorées)
├── main.py                    # point d'entrée
├── requirements.txt
└── .gitignore
```

## Identifiants utilisés

| Champ | Valeur |
|-------|--------|
| Username | `tomsmith` |
| Password | `SuperSecretPassword!` |
