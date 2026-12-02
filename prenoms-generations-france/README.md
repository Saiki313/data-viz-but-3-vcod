# Les prénoms en France : évolutions et générations

## 1. Présentation du projet

Ce projet répond à la question : **comment la popularité des prénoms a-t-elle évolué au fil des générations ?**

Le tableau de bord interactif permet d'explorer les prénoms attribués à la naissance en France, de comparer leur évolution dans le temps et d'identifier les prénoms les plus fréquents selon les décennies.

Le projet utilise **Python, Streamlit, Pandas et Plotly**.

## 2. Source des données

- Producteur : Institut national de la statistique et des études économiques (INSEE).
- Jeu de données : [Fichier des prénoms – INSEE](https://www.insee.fr/fr/statistiques/8595130).
- Jeu indiqué dans le sujet : [Fichier des prénoms depuis 1900 – data.gouv.fr](https://www.data.gouv.fr/datasets/fichier-des-prenoms-depuis-1900).
- Fichier utilisé : fichier national de la diffusion de juillet 2026, couvrant les naissances de 1900 à 2025.
- Format : CSV dans une archive ZIP.
- Licence : Licence Ouverte / Open Licence 2.0.

L'application télécharge automatiquement le fichier national au lancement. Il est également possible d'importer manuellement le ZIP ou le CSV depuis l'interface.

### Variables utilisées

| Variable | Signification |
|---|---|
| `SEXE` | Sexe : 1 masculin, 2 féminin dans le fichier INSEE |
| `PRENOM` | Premier prénom attribué |
| `PERIODE` | Année de naissance |
| `VALEUR` | Effectif associé au prénom |
| `RANG` | Classement calculé par l'INSEE, lorsqu'il est disponible |

Le code accepte également les anciens noms de colonnes du fichier national (`preusuel`, `annais`, `nombre`).

## 3. Préparation et traitement des données

Le traitement effectué dans `app.py` comprend les étapes suivantes :

1. Lecture du fichier ZIP ou CSV et harmonisation des noms de colonnes.
2. Conversion des années et des effectifs en valeurs numériques.
3. Nettoyage des lignes sans année, prénom, sexe ou effectif exploitable.
4. Regroupement des doublons éventuels par sexe, prénom et année.
5. Conservation des lignes correspondant aux prénoms rares dans les totaux servant de dénominateurs, sans les afficher comme un prénom individuel lorsqu'elles sont regroupées.
6. Calcul d'une fréquence relative pour 10 000 prénoms enregistrés du même sexe et de la même année ou décennie.

La fréquence relative permet de limiter l'effet des différences de taille entre générations. Elle reste une estimation, car les effectifs fournis par l'INSEE sont arrondis.

## 4. Fonctionnalités du tableau de bord

Les filtres permettent de choisir la catégorie de sexe, la période de naissance, le nombre de prénoms affichés et la mesure (effectif ou fréquence relative). L'utilisateur peut saisir jusqu'à cinq prénoms à comparer et choisir une décennie à examiner.

### Visualisation 1 – Évolution des prénoms dans le temps

Une courbe représente l'évolution annuelle des prénoms sélectionnés. L'utilisateur peut comparer les effectifs ou la fréquence relative pour 10 000 prénoms enregistrés. Cette représentation est adaptée à une série temporelle.

### Visualisation 2 – Classement des prénoms d'une décennie

Un diagramme en barres horizontales classe les prénoms les plus attribués pendant la décennie choisie. Les barres sont triées et les valeurs sont indiquées directement.

### Visualisation 3 – Popularité au fil des décennies

Une carte de chaleur compare la fréquence relative des prénoms les plus fréquents de la période choisie selon les décennies. La palette séquentielle permet de lire les niveaux sans créer de frontières artificielles.

L'application génère également un court commentaire à partir des valeurs filtrées : prénom le plus fréquent de la décennie, effectif associé et année du pic pour chaque prénom comparé.

## 5. Résultats et interprétation

Une publication de l'INSEE de septembre 2026, fondée sur le fichier complet des prénoms, met en évidence plusieurs évolutions importantes :

- Le nombre de prénoms différents attribués passe de **8 007 en 1946 à 65 940 en 2025**.
- Les cinq prénoms masculins les plus donnés représentent **32,5 %** des naissances masculines en 1946, contre **5,5 %** en 2025. Pour les filles, cette part passe de **21,3 % à 4,3 %**.
- En 1946, **Jean** est le prénom masculin le plus donné (53 380 occurrences) et **Marie** le prénom féminin le plus donné (31 090). En 2025, les prénoms en tête sont **Gabriel** chez les garçons (4 625) et **Louise** chez les filles (3 070).
- La popularité des prénoms est moins concentrée qu'autrefois : les parents choisissent parmi un éventail beaucoup plus large de prénoms. Les cycles de popularité sont également devenus plus courts.
- L'INSEE observe une accélération de la diversification après la loi du 8 janvier 1993, qui a libéralisé le choix des prénoms. À la fin des années 1990, le nombre de prénoms différents approche 600 pour 10 000 naissances féminines et 500 pour 10 000 naissances masculines.

**Interprétation :** le choix des prénoms s'est fortement diversifié entre les générations. Un prénom autrefois très dominant, comme Jean ou Marie, peut rester connu tout en étant beaucoup moins attribué aux nouvelles générations. La modification du cadre légal en 1993 constitue un élément de contexte important pour comprendre l'accélération de cette diversification. Il faut donc distinguer la notoriété historique d'un prénom et sa popularité actuelle.

Ces chiffres sont des repères publiés par l'INSEE. Les résultats détaillés du tableau de bord dépendent des filtres sélectionnés et sont calculés directement à partir du fichier public. Les effectifs de ce fichier sont arrondis et les valeurs inférieures au seuil de diffusion ne sont pas publiées pour chaque croisement sexe–prénom–année ; les résultats calculés à partir du fichier public peuvent donc différer légèrement des statistiques établies sur les données non arrondies.

L'analyse doit distinguer deux phénomènes :

- **Le nombre d'occurrences**, qui dépend à la fois de la popularité du prénom et de la taille de la génération.
- **La fréquence relative**, qui rapporte les occurrences à l'ensemble des prénoms enregistrés pour le même sexe et la même période.

Un prénom peut donc avoir davantage d'occurrences dans une décennie simplement parce que la génération est plus nombreuse. La fréquence relative aide à comparer sa popularité, mais doit être interprétée comme une estimation calculée à partir d'effectifs arrondis.

## 6. Règles d'intégrité et de lisibilité appliquées

Le tableau de bord applique les principes des supports GoldenViz étudiés en cours, notamment les règles de lisibilité 7 à 16 et les règles d'intégrité 17 à 25.

| Règle | Application dans le tableau de bord |
|---|---|
| 7 – Étiquettes lisibles | Titres d'axes explicites et années espacées sur la courbe. |
| 8 – Couleurs accessibles | Palette séquentielle perceptible pour la carte de chaleur ; les barres restent lisibles sans dépendre de la couleur. |
| 9 – Étiquetage direct | Valeurs écrites à côté des barres du classement. |
| 10 – Éviter le chartjunk | Fond sobre, absence d'effets 3D et grilles discrètes. |
| 11 – Limiter les catégories | Classement limité aux 5 à 15 premiers prénoms ; carte de chaleur limitée à 8 prénoms. |
| 12 – Trier les barres | Classement décroissant des effectifs. |
| 14 – Précision adaptée | Effectifs affichés en nombres entiers ; fréquences arrondies à deux décimales au survol. |
| 15 – Formatage temporel | Axe temporel exprimé en années, avec des graduations espacées. |
| 16 – Économie visuelle | Trois graphiques complémentaires, chacun répondant à une question distincte. |
| 17 – Échelle appropriée | Les axes quantitatifs des diagrammes en barres commencent à zéro ; l'axe de la courbe n'est pas tronqué. |
| 18 – Type de graphique | Courbe pour les années, barres pour les catégories, carte de chaleur pour comparer les décennies. |
| 19 – Palette continue | Palette Viridis et barre de couleur pour la fréquence relative. |
| 20 – Éviter les doubles axes | Aucune visualisation ne superpose deux axes verticaux. |
| 22 – Rapport hauteur/largeur | Dimensions cohérentes et lisibles pour chaque graphique. |
| 24 – Couleurs catégorielles | Une couleur unique pour le classement ; couleurs des courbes attribuées de façon stable pour une sélection donnée. |

Les règles 21 et 25 ne sont pas directement mobilisées : le tableau de bord n'utilise pas de graphique en aires ni de valeurs divergentes positives/négatives. La règle 23 concerne les histogrammes, qui ne sont pas nécessaires pour répondre à la question retenue.

## 7. Limites des données

- Les données recensent les prénoms attribués à la naissance, et non les personnes vivantes portant actuellement ces prénoms.
- L'INSEE signale une exhaustivité moins bonne pour les années antérieures à 1946.
- Les données antérieures à 2012 ne comprennent pas Mayotte ; à partir de 2012, le fichier national inclut la France y compris Mayotte.
- Dans la diffusion de juillet 2026, les effectifs sont arrondis au multiple de 5 le plus proche.
- Les effectifs inférieurs à 3 ne sont pas diffusés pour chaque croisement sexe–prénom–année. Une absence de valeur peut donc correspondre à un effectif sous le seuil et ne doit pas être interprétée automatiquement comme zéro.
- Les statistiques reposent sur les prénoms enregistrés à l'état civil et peuvent comporter des omissions ou des corrections.

Ces limites sont rappelées dans l'application afin d'éviter les conclusions excessives.

## 8. Installation et exécution

Prérequis : Python 3.10 ou plus récent.

### Windows (PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

L'application s'ouvre dans le navigateur. Une connexion Internet est nécessaire pour le téléchargement automatique des données. En cas de problème, télécharger le fichier national depuis le site de l'INSEE et l'importer dans le panneau latéral.

## 9. Déploiement Streamlit Community Cloud

1. Déposer les fichiers du projet dans un dépôt GitHub.
2. Ouvrir [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connecter le compte GitHub et sélectionner le dépôt.
4. Choisir `app.py` comme fichier principal.
5. Lancer le déploiement.

Le fichier `requirements.txt` permet à Streamlit d'installer les dépendances.

## 10. Sources

- [INSEE – Fichier des prénoms, juillet 2026](https://www.insee.fr/fr/statistiques/8595130)
- [INSEE Première n° 2127 – 80 ans de prénoms : de plus en plus de diversité, septembre 2026](https://www.insee.fr/fr/statistiques/9040114)
- [data.gouv.fr – Fichier des prénoms depuis 1900](https://www.data.gouv.fr/datasets/fichier-des-prenoms-depuis-1900)
- [GoldenViz – Lisibilité](https://goldenviz.org/fr/readability.html)
- [GoldenViz – Intégrité](https://goldenviz.org/fr/integrity.html)
