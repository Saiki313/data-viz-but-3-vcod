# IVAL — performances des lycées

Application Streamlit pour explorer les indicateurs de valeur ajoutée des lycées généraux et technologiques.

## Lancer localement

```bash
pip install -r requirements.txt
streamlit run app.py
```

L’application charge directement le CSV public depuis data.gouv.fr et met le résultat en cache pendant 24 heures. Une connexion Internet est donc nécessaire.

## Analyse et interprétation

Le graphique met en regard le taux de réussite observé et la valeur ajoutée. Deux lycées ayant des taux bruts différents peuvent obtenir une lecture différente une fois comparés à leurs résultats attendus, établis selon les caractéristiques des élèves. Une valeur ajoutée positive signifie que le résultat observé dépasse l’attendu ; une valeur négative signifie l’inverse. Elle ne constitue pas un classement absolu de la qualité d’un lycée. Les taux attendus et certaines valeurs ajoutées peuvent être indisponibles pour les petits effectifs, conformément à la méthodologie IVAL.

Le jeu actuel est diffusé par la DEPP sur [data.gouv.fr](https://www.data.gouv.fr/datasets/indicateurs-de-valeur-ajoutee-des-lycees-denseignement-general-et-technologique-2). Le CSV est chargé depuis son URL de ressource ; les filtres région, département et année apparaissent si les champs sont présents. Les noms de colonnes disponibles sont présentés si la structure évolue.

## Règles GoldenViz appliquées

1. Titre formulé comme la question d’analyse.
2. Axes nommés avec unités.
3. Ligne de référence à zéro pour interpréter la valeur ajoutée.
4. Palette divergente centrée sur zéro et cohérente avec le signe.
5. Informations détaillées accessibles au survol, sans surcharger le graphique.
6. Filtres permettant de comparer les établissements et territoires.
7. Mention des limites de l’indicateur et des seuils d’effectifs.

## Déploiement

Publier ce dépôt sur GitHub puis créer une application sur [Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud), en indiquant `app.py` comme fichier principal. Aucun secret ni fichier de données local n’est requis.
