# Partie 1 – Intégrité des visualisations (règles 17 à 25)

Les règles de cette partie viennent du chapitre « Intégrité » de GoldenViz. Elles visent à éviter qu'un choix de représentation exagère, masque ou déforme l'information.

## Règle 17 – Échelle appropriée

**Problème :** l'exemple présente un diagramme en barres dont l'axe vertical commence à 94 % au lieu de zéro. Les différences entre les marques semblent donc beaucoup plus importantes qu'elles ne le sont réellement.

**Conséquence sur l'interprétation :** le lecteur peut croire que les écarts entre les valeurs sont considérables et surestimer les différences.

**Correction :** commencer l'axe à zéro pour les diagrammes en barres. Pour les courbes, choisir une échelle adaptée et éviter de tronquer l'axe dans le but d'accentuer une évolution.

## Règle 18 – Choisir le bon type de graphique

**Problème :** l'exemple utilise une courbe pour comparer les ventes de différentes régions. La ligne relie des catégories indépendantes comme s'il existait une continuité entre elles.

**Conséquence sur l'interprétation :** le lecteur peut interpréter à tort les différences comme une évolution ou une tendance.

**Correction :** utiliser des diagrammes en barres pour comparer des catégories, des courbes pour les évolutions temporelles, des nuages de points pour les relations entre variables et des histogrammes pour les distributions.

## Règle 19 – Choisir une bonne palette de couleurs continues

**Problème :** l'exemple montre une carte de chaleur utilisant une palette arc-en-ciel. Les changements de couleurs sont irréguliers et peuvent créer de fausses séparations entre les valeurs.

**Conséquence sur l'interprétation :** certaines zones peuvent sembler particulièrement importantes alors que les différences numériques ne le justifient pas.

**Correction :** utiliser une palette progressive et perceptuellement cohérente, comme Viridis, accompagnée d'une échelle de couleurs indiquant clairement les valeurs.

## Règle 20 – Éviter les doubles axes

**Problème :** l'exemple représente le chiffre d'affaires et la marge sur un même graphique, avec deux axes verticaux différents.

**Conséquence sur l'interprétation :** le choix des échelles peut donner l'impression que les deux variables évoluent de manière similaire ou qu'elles sont directement liées, alors que leurs unités sont différentes.

**Correction :** privilégier deux graphiques séparés ou, lorsque la comparaison des évolutions relatives est pertinente, ramener les deux séries à une même base de référence, par exemple un indice 100.

## Règle 21 – Respecter la base des graphiques en aires

**Problème :** l'exemple montre un graphique en aires dont la surface commence à une valeur supérieure à zéro. La partie colorée donne une impression visuelle exagérée de l'évolution.

**Conséquence sur l'interprétation :** le lecteur peut surestimer l'augmentation ou la diminution représentée.

**Correction :** faire commencer la surface à zéro lorsque l'on représente une quantité absolue, ou utiliser un graphique en courbes lorsque la surface n'apporte pas d'information pertinente.

## Règle 22 – Respecter un rapport hauteur/largeur cohérent

**Problème :** l'exemple compare deux graphiques représentant les mêmes données, mais avec des proportions différentes. Le graphique très large aplatit la tendance, tandis qu'une figure plus équilibrée rend l'évolution plus visible.

**Conséquence sur l'interprétation :** les pentes et les variations peuvent sembler plus faibles ou plus importantes simplement à cause de la forme du graphique.

**Correction :** choisir des proportions adaptées aux données et conserver un rapport hauteur/largeur cohérent, sans déformer artificiellement les tendances.

## Règle 23 – Choisir correctement les classes d'un histogramme

**Problème :** l'exemple montre un histogramme avec trop peu de classes, ce qui masque la forme réelle de la distribution. Un nombre excessif de classes peut également faire apparaître des variations artificielles.

**Conséquence sur l'interprétation :** le lecteur risque de mal comprendre la répartition des données, de ne pas repérer certaines concentrations ou de croire à des irrégularités inexistantes.

**Correction :** choisir une largeur et un nombre de classes adaptés à la distribution et à la taille de l'échantillon. Des méthodes comme Freedman-Diaconis peuvent aider à déterminer ce découpage.

## Règle 24 – Maintenir une cohérence des couleurs catégorielles

**Problème :** dans l'exemple, une catégorie est affichée dans une couleur différente des autres, sans justification particulière.

**Conséquence sur l'interprétation :** cette catégorie semble avoir une importance ou une caractéristique particulière, alors que ce n'est pas forcément le cas.

**Correction :** conserver une même couleur pour une même catégorie d'un graphique à l'autre. Une couleur différente doit être réservée à une mise en évidence volontaire et expliquée.

## Règle 25 – Afficher la référence zéro pour les valeurs positives et négatives

**Problème :** l'exemple représente des bénéfices positifs et négatifs sans rendre suffisamment visible la ligne zéro.

**Conséquence sur l'interprétation :** le lecteur peut avoir des difficultés à distinguer les valeurs positives des pertes et à comparer correctement leur importance.

**Correction :** afficher clairement une ligne de référence à zéro et faire partir les barres positives et négatives de cette référence.

## Bilan

Ces neuf règles montrent qu'un graphique peut modifier le message transmis par les données même lorsque les chiffres sont exacts. Le choix de l'échelle, du type de graphique, des couleurs, des proportions et du découpage des classes est donc essentiel pour éviter les interprétations trompeuses.

**Source :** [GoldenViz – Intégrité](https://goldenviz.org/fr/integrity.html).
