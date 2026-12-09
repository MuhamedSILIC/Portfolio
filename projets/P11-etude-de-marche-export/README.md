# Projet 11 : Étude de marché pour l'export de volaille

**La Poule qui Chante, producteur français de poulet bio** | Septembre 2026 | Master Data Analyst, OpenClassrooms

> Parmi près de 200 pays, lesquels prospecter en premier pour exporter un poulet bio français ?

Bilans alimentaires FAO 2017 enrichis par une grille PESTEL de cinq indicateurs Banque mondiale récupérés par API. Après nettoyage documenté (aucune valeur inventée), une ACP résume l'information, puis une CAH et un K-means sont confrontés : ils concordent à 92 % et font ressortir une famille de 15 marchés qui consomment beaucoup de volaille sans en produire.

## Résultats clés

- **160** pays retenus, 98 % de la population mondiale
- **92 %** de concordance entre CAH et K-means
- **4** marchés prioritaires : Émirats, Koweït, Oman, Hong-Kong

## Démarche

1. Collecte FAO et indicateurs PESTEL Banque mondiale
2. Traitement documenté des valeurs manquantes et des doublons
3. ACP : 4 axes conservent 70 % de l'information
4. CAH (Ward) et K-means, choix de k par le coude
5. Contrôle de concordance et liste courte de pays

## Technologies et méthodes

Python, pandas, Matplotlib, Seaborn, Plotly, scikit-learn, SciPy, statsmodels, Nettoyage et qualité, Machine learning

## Visuels

![Les pays projetés sur le premier plan factoriel.](../../assets/img/P11/projection-acp.webp)
*Les pays projetés sur le premier plan factoriel.*

![Cercle des corrélations : développement du marché et dépendance aux importations.](../../assets/img/P11/cercle-correlations.webp)
*Cercle des corrélations : développement du marché et dépendance aux importations.*

![Dendrogramme de la classification hiérarchique (Ward).](../../assets/img/P11/dendrogramme.webp)
*Dendrogramme de la classification hiérarchique (Ward).*

![Consommation, dépendance aux importations et PIB par habitant.](../../assets/img/P11/dependance-import.webp)
*Consommation, dépendance aux importations et PIB par habitant.*

![Les quatre marchés recommandés.](../../assets/img/P11/quatre-marches.webp)
*Les quatre marchés recommandés.*

## Livrables

| Fichier | Contenu |
|---|---|
| [Silic_Muhamed_1_preparation_nettoyage_analyse_exploratoire_082026.ipynb](Silic_Muhamed_1_preparation_nettoyage_analyse_exploratoire_082026.ipynb) | Notebook 1 : préparation et exploration |
| [Silic_Muhamed_2_clustering_visualisations_082026.ipynb](Silic_Muhamed_2_clustering_visualisations_082026.ipynb) | Notebook 2 : ACP et clustering |
| [Silic_Muhamed_3_presentation_092026.pdf](Silic_Muhamed_3_presentation_092026.pdf) | Présentation au COMEX (PDF) |
| [Silic_Muhamed_3_presentation_092026.pptx](Silic_Muhamed_3_presentation_092026.pptx) | Présentation (PowerPoint) |

[Retour au portfolio](../../README.md)
