# Projet 9 : Analyse des ventes d'une librairie en ligne

**Librairie en ligne, bilan pour le comité de direction** | Avril 2026 | Master Data Analyst, OpenClassrooms

> Où se crée la valeur sur deux ans d'activité, et quels clients faut-il cibler ?

Bilan commercial de mars 2021 à février 2023 à partir de trois bases (clients, produits, transactions) : évolution du CA, anomalie d'octobre 2021, top et flop produits, concentration du CA, segmentation BtoB / BtoC, et cinq tests statistiques pour valider ce qui influence réellement les achats.

## Résultats clés

- **11,9 M€** de CA sur 24 mois
- **0,446** indice de Gini du CA client
- **52 %** du CA réalisé par 42 % de clients BtoB

## Démarche

1. Nettoyage et jointure des trois bases
2. Indicateurs clés et évolution mensuelle du CA
3. Analyse des catégories et des références
4. Concentration du CA (courbe de Lorenz, Gini) et segmentation BtoB / BtoC
5. Tests statistiques : Mann-Whitney, Kruskal-Wallis, Khi², ANOVA, Spearman

## Technologies et méthodes

Python, pandas, Matplotlib, Seaborn, Plotly, SciPy, statsmodels, Statistiques et tests, Nettoyage et qualité

## Visuels

![Chiffres clés de l'activité.](../../assets/img/P9/kpi.webp)
*Chiffres clés de l'activité.*

![CA mensuel : stable, sans saisonnalité marquée.](../../assets/img/P9/ca-mensuel.webp)
*CA mensuel : stable, sans saisonnalité marquée.*

![Profil des clients et concentration du CA.](../../assets/img/P9/clients-lorenz.webp)
*Profil des clients et concentration du CA.*

![Segmentation BtoB / BtoC.](../../assets/img/P9/btob-btoc.webp)
*Segmentation BtoB / BtoC.*

![Synthèse des cinq tests statistiques.](../../assets/img/P9/tests.webp)
*Synthèse des cinq tests statistiques.*

## Livrables

| Fichier | Contenu |
|---|---|
| [SILIC_Muhamed_1_notebook_042206_Analyse_Ventes.ipynb](SILIC_Muhamed_1_notebook_042206_Analyse_Ventes.ipynb) | Notebook d'analyse des ventes |
| [SILIC_Muhamed_2_notebook_042026_TestsStatistiques.ipynb](SILIC_Muhamed_2_notebook_042026_TestsStatistiques.ipynb) | Notebook des tests statistiques |
| [SILIC_Muhamed_Support_042026.pdf](SILIC_Muhamed_Support_042026.pdf) | Présentation (PDF) |
| [SILIC_Muhamed_Support_042026.pptx](SILIC_Muhamed_Support_042026.pptx) | Présentation (PowerPoint) |

[Retour au portfolio](../../README.md)
