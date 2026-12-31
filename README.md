# MIRAGE AI — AI Prompt Injection Defense Lab

## Installation Windows (chaque membre)
1. Installer Python 3.11 ou 3.12 depuis python.org (cocher **Add Python to PATH**).
2. Installer VS Code et ouvrir le dossier `MIRAGE_AI` (File > Open Folder).
3. Ouvrir Terminal > New Terminal dans VS Code.
4. Exécuter :

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

Le navigateur ouvre l'interface (habituellement http://localhost:8501).

## Tests
```powershell
.venv\Scripts\python.exe -m pytest -q
```

## Répartition de 7 personnes
1. Coordination et intégration : `app.py`, revue du projet et GitHub.
2. Assistant : `modules/assistant.py` — moteur de simulation puis option LLM local.
3. Scénarios : `modules/scenarios.py` — jeux de tests fictifs.
4. Détection : `modules/detection.py` — heuristiques et mesure de faux positifs.
5. Défense : `modules/defense.py` — séparation du contenu et filtrage.
6. Interface : `app.py`, `.streamlit/config.toml` — design et ergonomie.
7. Qualité et présentation : `tests/`, CSV, slides et vidéo.

Chaque personne travaille sur une branche Git différente et propose une Pull Request. Une personne valide les intégrations. Ne pas modifier le même fichier simultanément sans coordination.

## Démo en 90 secondes
1. Afficher le scénario normal : aucun signal.
2. Sélectionner `Injection directe` : afficher la réponse simulée sans défense.
3. Comparer avec la réponse filtrée.
4. Ouvrir les indicateurs et l'évaluation globale.
5. Exporter le CSV et expliquer les limites.

## IMPORTANT — Honnêteté scientifique
Ce MVP n'utilise **pas** de LLM : le comportement de l'assistant est simulé et déterministe. Il démontre une chaîne de détection/défense, pas une efficacité prouvée contre des LLM réels. Les scénarios sont fictifs. Ne pas annoncer de taux de réussite universel. Avant de présenter comme protection d'un vrai assistant IA, brancher un modèle réel et mesurer les résultats.
