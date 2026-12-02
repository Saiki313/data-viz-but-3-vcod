# Les prénoms en France : évolutions et générations

## Présentation

Ce projet répond à la question : **comment la popularité des prénoms a-t-elle évolué au fil des générations ?** Il propose un tableau de bord interactif développé avec Python, Streamlit, Pandas et Plotly.

## Données

Source : [INSEE – Fichier des prénoms](https://www.insee.fr/fr/statistiques/8595130), diffusion de juillet 2026 (naissances de 1900 à 2025). Le fichier peut être téléchargé automatiquement par l'application ou importé au format ZIP/CSV.

Les variables utilisées sont le sexe, le prénom, l'année de naissance et l'effectif enregistré. Les données sont nettoyées, les colonnes harmonisées et les doublons éventuels regroupés. L'application calcule aussi une fréquence pour 10 000 prénoms enregistrés, afin de comparer les périodes malgré les différences de taille des générations.

## Fonctionnement du tableau de bord

Les filtres permettent de choisir le sexe, la période, le nombre de prénoms et la mesure affichée. Il est également possible de comparer plusieurs prénoms et de sélectionner une décennie.

Trois graphiques sont proposés :

1. **Courbe temporelle :** suit l'évolution annuelle de plusieurs prénoms.
2. **Barres horizontales :** classe les prénoms les plus attribués pendant une décennie.
3. **Carte de chaleur :** compare la fréquence des prénoms d'une décennie à l'autre.

## Résultats et interprétation

L'INSEE constate une forte diversification des prénoms : le nombre de prénoms différents attribués passe de **8 007 en 1946 à 65 940 en 2025**. Les cinq prénoms masculins les plus donnés représentent 32,5 % des naissances masculines en 1946, contre 5,5 % en 2025. En 1946, Jean et Marie sont en tête ; en 2025, Gabriel et Louise occupent respectivement les premières places chez les garçons et les filles.

Ces évolutions montrent que les choix se sont diversifiés et que les prénoms dominants changent selon les générations. Il faut distinguer le nombre d'occurrences de la fréquence relative : un effectif plus élevé peut aussi être lié à une génération plus nombreuse.

## Intégrité et lisibilité des visualisations

Le tableau de bord applique notamment les règles suivantes étudiées avec GoldenViz :

- **Règle 7 – Étiquettes lisibles :** axes nommés et graduations temporelles espacées.
- **Règle 8 – Couleurs accessibles :** les informations restent compréhensibles grâce aux libellés et aux valeurs, pas seulement grâce aux couleurs.
- **Règle 9 – Étiquetage direct :** les valeurs sont affichées au bout des barres.
- **Règle 10 – Éviter le chartjunk :** fond sobre et grilles discrètes.
- **Règle 12 – Trier les barres :** classement par effectif.
- **Règle 14 – Précision adaptée :** effectifs en nombres entiers et fréquences arrondies.
- **Règle 16 – Économie visuelle :** trois graphiques complémentaires, chacun répondant à une question distincte.
- **Règle 17 – Échelle appropriée :** les axes quantitatifs commencent à zéro.
- **Règle 18 – Type de graphique adapté :** courbe pour le temps, barres pour le classement, carte de chaleur pour comparer les décennies.
- **Règle 19 – Palette continue :** palette Viridis pour la carte de chaleur.
- **Règle 20 – Éviter les doubles axes :** aucune visualisation ne superpose deux axes verticaux.
- **Règle 24 – Cohérence des couleurs catégorielles :** les couleurs associées aux prénoms comparés restent stables dans le graphique temporel.

Les règles 21, 23 et 25 ne sont pas directement mobilisées, car le tableau de bord ne comporte ni graphique en aires, ni histogramme, ni données positives et négatives.

## Limites

Les données décrivent les prénoms attribués à la naissance, et non les personnes qui portent actuellement ces prénoms. L'INSEE signale une exhaustivité moins bonne avant 1946. Les effectifs diffusés sont arrondis et les valeurs inférieures au seuil de diffusion ne sont pas toutes publiées : une valeur absente ne signifie donc pas nécessairement zéro.

## Installation et lancement

Prérequis : Python 3.10 ou plus récent. Depuis le dossier du projet :

```bash
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

Une connexion Internet est nécessaire pour le téléchargement automatique des données. Le fichier peut aussi être importé manuellement dans l'application.

## Sources

- [INSEE – Fichier des prénoms](https://www.insee.fr/fr/statistiques/8595130)
- [INSEE Première n° 2127 – 80 ans de prénoms : de plus en plus de diversité](https://www.insee.fr/fr/statistiques/9040114)
- [data.gouv.fr – Fichier des prénoms depuis 1900](https://www.data.gouv.fr/datasets/fichier-des-prenoms-depuis-1900)
- [GoldenViz – Intégrité des visualisations](https://goldenviz.org/fr/integrity.html)
