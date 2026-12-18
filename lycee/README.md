# Les taux de réussite reflètent-ils la performance des lycées ?

**Exercice de visualisation de données — application Streamlit**

## Problématique

Un lycée qui obtient 95 % de réussite au baccalauréat est-il nécessairement plus performant qu’un lycée à 85 % ? Le taux brut décrit le résultat à l’examen, mais ne tient pas à lui seul compte du profil des élèves accueillis. Cette application met ce taux en regard de la valeur ajoutée (IVAL), qui compare le résultat observé au résultat attendu au regard des caractéristiques des élèves.

## Ce que montre l’application

Le nuage de points place chaque ligne disponible du fichier sur deux axes : taux brut de réussite et valeur ajoutée. La ligne horizontale à zéro distingue les résultats inférieurs ou supérieurs à l’attendu. Les filtres proposés par le jeu de données permettent de réduire l’analyse par région, département ou année ; le tableau sert à examiner des établissements précis.

La lecture attendue est qu’un taux brut élevé ne suffit pas à conclure qu’un lycée a davantage contribué à la réussite de ses élèves. Un établissement avec un taux inférieur peut dépasser davantage le résultat attendu compte tenu du profil de ses élèves. Inversement, un résultat brut très élevé peut être proche ou inférieur à l’attendu. Il faut donc lire les deux indicateurs ensemble. La valeur ajoutée reste une mesure relative : elle n’est ni une note globale ni une preuve de causalité.

**Conclusion :** pour comparer les lycées, le taux de réussite seul donne une image incomplète. Le croiser avec la valeur ajoutée apporte un éclairage plus juste sur les résultats au regard des élèves accueillis. L’application permet de vérifier cette interprétation sur les établissements et territoires sélectionnés ; elle ne prétend pas établir un palmarès universel.

## Données et limites

Source : [Indicateurs de valeur ajoutée des lycées d’enseignement général et technologique — data.gouv.fr](https://www.data.gouv.fr/datasets/indicateurs-de-valeur-ajoutee-des-lycees-denseignement-general-et-technologique-2), producteur : DEPP, ministère de l’Éducation nationale. L’application charge le CSV depuis la ressource publique et conserve les données en cache pendant 24 heures.

Les indicateurs peuvent être absents lorsque les seuils d’effectifs ne sont pas atteints. Les IVAL tiennent compte de caractéristiques scolaires et sociodémographiques, mais ne résument pas toutes les dimensions de l’enseignement. Une association entre taux brut et valeur ajoutée ne permet pas, à elle seule, d’expliquer les causes des résultats.

## Règles GoldenViz mobilisées

- Titre formulé comme la question à examiner.
- Axes nommés avec les unités des indicateurs.
- Ligne de référence à zéro pour interpréter la valeur ajoutée.
- Palette divergente centrée sur zéro pour distinguer les valeurs positives et négatives.
- Étiquettes détaillées au survol afin de garder le graphique lisible.
- Filtres pour comparer les établissements et territoires pertinents.
- Limites et précautions d’interprétation explicitées à proximité du graphique.

## Lancer l’application

```bash
pip install -r requirements.txt
streamlit run app.py
```

Une connexion Internet est nécessaire pour récupérer le fichier de données.

## Déploiement

Le dépôt peut être publié sur GitHub puis connecté à [Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud). Définir `app.py` comme fichier principal. Aucun fichier de données local ni secret n’est requis.
