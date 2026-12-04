# Une même donnée, plusieurs interprétations : les émissions de CO₂

Cours de Data Visualization – BUT Science des Données (VCOD)

- **Données** : [Our World in Data – co2-data](https://github.com/owid/co2-data) (CO₂ fossile + ciment, Global Carbon Project)
- **Cadre** : [Les 25 règles d'or de la visualisation de données (GoldenViz)](https://goldenviz.org/fr/)
- **Code** : [`analyse_co2.py`](analyse_co2.py) (Python, pandas + Matplotlib), il télécharge le CSV et régénère les figures

**Problématique** : quels pays contribuent le plus aux émissions de CO₂, et comment notre interprétation change-t-elle selon les indicateurs et les représentations utilisés ?

**Réponse courte** : il n'y a pas un seul classement. La Chine est n°1 en émissions annuelles, les États-Unis en émissions cumulées depuis 1750, le Qatar par habitant. Chaque indicateur répond à une question différente.

Année de référence : 2024. Les agrégats (« World », « Europe »…) sont exclus, je garde uniquement les lignes avec un code ISO.

---

## 1. Deux visualisations, deux histoires

![Total vs par habitant](figures/fig1_total_vs_habitant.png)

Ce sont les mêmes données, mais pas le même indicateur.

- **En total**, la Chine arrive en tête avec 12 401 Mt (33 % du total mondial), devant les États-Unis (4 912 Mt) et l'Inde (3 176 Mt). Dix pays émettent 71 % du CO₂ mondial alors qu'ils représentent environ 49 % de la population. Mais les plus gros émetteurs sont aussi les plus peuplés.
- **Par habitant**, le classement s'inverse : le top 10 est dominé par des pays pétroliers peu peuplés (Qatar 33,2 t/hab, Bahreïn, Koweït, EAU). La Chine n'est même plus dans le top 10 (8,7 t/hab) et l'Inde est très en dessous (2,2 t/hab). Un Qatari émet environ 15 fois plus qu'un Indien, mais le Qatar pèse moins de 0,3 % du total mondial.

Les deux lectures sont exactes. Elles répondent à deux questions : *quel pays pèse le plus sur le climat ?* (total) et *quel mode de vie émet le plus par personne ?* (par habitant).

---

## 2. L'effet de la période et de l'échelle

![Périodes](figures/fig2_periodes.png)

Le choix de la fenêtre temporelle change le « principal responsable » :

| Période | Pays en tête | Chiffre clé |
|---|---|---|
| Flux annuel (2024) | Chine | 12 401 Mt |
| Cumul depuis 1750 | États-Unis | 434 308 Mt (Chine : 286 063 Mt) |
| Variation 1990 → 2024 | Chine en volume, Inde en % | Chine +9 913 Mt (+398 %), Inde +444 %, États-Unis −4 %, Allemagne −46 %, France −34 % |

Le CO₂ reste très longtemps dans l'atmosphère : c'est le stock cumulé qui compte pour le réchauffement actuel, pas seulement le flux annuel. Sur ce critère, les États-Unis ont émis environ 1,5 fois plus que la Chine. Un graphique limité à 1990-2024 raconte surtout la montée de l'Asie, alors qu'un graphique s'arrêtant en 1950 raconterait l'inverse.

**L'échelle** joue aussi. Un axe tronqué (voir la section 3) exagère les écarts, et une échelle logarithmique (utilisée dans la section 4) permet de comparer des pays de tailles très différentes mais écrase l'intuition des proportions, d'où l'importance de la signaler.

---

## 3. Mauvaise version (à ne pas faire)

![Mauvais exemple](figures/fig4_mauvais_exemple.png)

Ce graphique accumule les défauts : titre vide de sens (« CO2 »), ni unité, ni année, ni source, axe des y tronqué à 500 (la différence entre pays est exagérée), palette arc-en-ciel sans signification (`jet`), barres non triées, noms de pays en diagonale. Avec un tel graphique, le lecteur ne peut ni comprendre ce qui est mesuré, ni se fier aux écarts visuels.

---

## 4. Version améliorée

![Nuage amélioré](figures/fig5_ameliore_nuage.png)

Un seul graphique pour les deux indicateurs : chaque point est un pays (axe x = émissions totales, axe y = par habitant, taille = population). On voit d'un coup d'œil que la Chine et l'Inde sont « grosses » mais à des niveaux par habitant très différents, que les États-Unis cumulent un gros total et un fort niveau par habitant, et que le Qatar est un petit pays très émetteur par personne. La ligne en pointillé indique la moyenne pondérée de ces pays (4,6 t/hab).

### Règles GoldenViz mobilisées

| N° | Règle | Application |
|---|---|---|
| 1 | Titre clair | Chaque graphique a un titre qui énonce le message et l'année. |
| 2 et 3 | Étiquettes d'axes, unités et échelle | Axes nommés avec leur unité (Mt CO₂, t CO₂/hab), échelle log signalée dans l'axe. |
| 5 | Contexte d'annotation | Ligne de la moyenne pondérée et pays clés étiquetés. |
| 8 | Accessibilité des couleurs | Palette Okabe-Ito (lisible en cas de daltonisme) à la place de `jet`. |
| 9 | Étiquetage direct | Noms des pays écrits directement sur les points et les courbes, pas de légende à décoder. |
| 12 | Trier les barres catégorielles | Barres triées par valeur dans les diagrammes. |
| 17 | Échelle appropriée | Barres à partir de zéro ; l'échelle log du nuage de points est justifiée par l'écart d'ordres de grandeur et indiquée. |

---

## 5. Limites et risques de mauvaise interprétation

1. **Émissions territoriales ≠ responsabilité.** Les données comptent le CO₂ émis sur le territoire. Une partie des émissions chinoises sert à produire des biens consommés ailleurs. En consommation, la France passe de 3,9 à 6,0 t/hab, le Royaume-Uni de 4,6 à 7,2 t/hab, alors que la Chine baisse de 8,7 à 7,7 t/hab.
2. **Aucun indicateur ne suffit seul.** Le total masque la population, le par-habitant masque le poids réel du pays.
3. **Moyenne ≠ individu.** Une moyenne nationale cache les inégalités internes (riches/pauvres, urbain/rural).
4. **Choix arbitraires à documenter.** J'ai gardé les pays de plus d'1 million d'habitants pour le classement par habitant, sinon on comparerait des micro-territoires. Le top 10 dépend de ce seuil.
5. **Périmètre limité.** Je ne compte que le CO₂ fossile et le ciment, sans la déforestation ni les autres gaz à effet de serre (méthane…), ce qui peut modifier le classement.
6. **Incertitude non représentée.** Ce sont des estimations, parfois peu fiables selon les pays, et les petits écarts entre pays proches dans le classement ne sont pas forcément significatifs.

---

## Conclusion

On peut affirmer sans déformer l'information que la Chine émet aujourd'hui le plus de CO₂ (un tiers du total), que les États-Unis restent les plus gros émetteurs historiques et que les pays du Golfe sont les plus gros émetteurs par habitant. Aucun de ces classements n'est faux : un graphique honnête doit dire à quelle question il répond.

## Reproduire

```bash
pip install pandas matplotlib
python analyse_co2.py
```

```
README.md
analyse_co2.py
figures/
  fig1_total_vs_habitant.png
  fig2_periodes.png
  fig4_mauvais_exemple.png
  fig5_ameliore_nuage.png
```
