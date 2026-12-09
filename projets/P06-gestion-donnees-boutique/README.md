# Projet 6 : Gestion des données d'une boutique en ligne

**BottleNeck, caviste en ligne** | Septembre 2025 | Master Data Analyst, OpenClassrooms

> Comment réconcilier l'ERP et le site web pour fiabiliser le suivi des ventes, des stocks et des marges ?

Rapprochement de trois sources (ERP, export du site, table de liaison) après nettoyage : prix négatifs, SKU vides ou en double, statuts de stock incohérents. Les prix atypiques sont repérés par z-score et écart interquartile, puis le CA, la valorisation du stock et les marges sont analysés par produit et par type.

## Résultats clés

- **61 %** du catalogue fait 80 % du CA
- **298,6 k€** de stock valorisé
- **35** prix d'achat atypiques identifiés

## Démarche

1. Diagnostic de qualité des trois fichiers
2. Nettoyage (prix négatifs, doublons de SKU, statuts de stock)
3. Jointure ERP / site web via la table de liaison
4. Détection des prix atypiques (z-score, IQR)
5. Analyse du CA (Pareto), des stocks, des marges et des corrélations

## Technologies et méthodes

Python, pandas, Matplotlib, Seaborn, Plotly, Nettoyage et qualité, Statistiques et tests

## Visuels

![Taux de marge moyen par type de produit : cognac et whisky en tête, champagne en bas.](../../assets/img/P6/marge-type.webp)
*Taux de marge moyen par type de produit : cognac et whisky en tête, champagne en bas.*

![Matrice de corrélation entre prix, stock, ventes et marge.](../../assets/img/P6/correlations.webp)
*Matrice de corrélation entre prix, stock, ventes et marge.*

![Distribution des prix d'achat et valeurs atypiques.](../../assets/img/P6/boxplot-prix.webp)
*Distribution des prix d'achat et valeurs atypiques.*

![Seuil haut de l'écart interquartile.](../../assets/img/P6/histo-outliers.webp)
*Seuil haut de l'écart interquartile.*

## Livrables

| Fichier | Contenu |
|---|---|
| [Silic_Muhamed_1_notebook_092025.ipynb](Silic_Muhamed_1_notebook_092025.ipynb) | Notebook d'analyse |
| [Silic_Muhamed_2_presentation_092025.pdf](Silic_Muhamed_2_presentation_092025.pdf) | Présentation (PDF) |
| [Silic_Muhamed_2_presentation_092025.pptx](Silic_Muhamed_2_presentation_092025.pptx) | Présentation (PowerPoint) |

[Retour au portfolio](../../README.md)
