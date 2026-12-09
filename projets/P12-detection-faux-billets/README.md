# Projet 12 : Détection automatique de faux billets

**ONCFM, lutte contre la contrefaçon monétaire** | Novembre 2026 | Master Data Analyst, OpenClassrooms

> Peut-on dire si un billet est faux à partir de six mesures géométriques, en bloquant le moins possible de vrais billets ?

Comparaison de quatre algorithmes (régression logistique, KNN, random forest, K-means) dans un pipeline sans fuite de données : imputation par régression, standardisation, réglage par validation croisée et priorité au rappel sur les faux. La régression logistique, la plus stable et la plus lisible, est livrée dans un script de prédiction en ligne de commande.

## Résultats clés

- **98,4 %** des faux billets détectés
- **99,3 %** de billets bien classés
- **0** vrai billet bloqué sur le jeu de test

## Démarche

1. Exploration : ce qui distingue un faux billet
2. Imputation de margin_low par régression linéaire
3. Pipeline commun, découpage stratifié, validation croisée à 5 plis
4. Comparaison des quatre modèles (rappel, précision, F1)
5. Choix du modèle et réglage du seuil
6. Script de production detection_billet.py

## Technologies et méthodes

Python, pandas, Matplotlib, Seaborn, Plotly, scikit-learn, SciPy, statsmodels, Statistiques et tests, Machine learning

## Exemple d'utilisation

**Utilisation du script de prédiction**

```bash
$ python detection_billet.py --entrainer billets.csv
Modèle entraîné sur 1500 billets (500 faux)

$ python detection_billet.py --csv billets_production.csv
 id   prediction    % vrai
 A_1  FAUX BILLET    0,11 %
 A_2  FAUX BILLET    0,01 %
 A_3  FAUX BILLET    0,03 %
 A_4  Vrai billet   97,94 %
 A_5  Vrai billet   99,99 %

$ python detection_billet.py --csv billets_production.csv --binaire
0 0 0 1 1
```

Résultat : Le script est livré sous le nom Silic_Muhamed_2_script_112026.py. Options : --valeurs pour un billet saisi à la main, --seuil pour ajuster la sévérité, --sortie pour exporter en CSV.

## Visuels

![Matrices de confusion des quatre modèles sur 300 billets de test.](../../assets/img/P12/matrices-confusion.webp)
*Matrices de confusion des quatre modèles sur 300 billets de test.*

![Coefficients de la régression logistique : la longueur signale un vrai billet, les marges un faux.](../../assets/img/P12/coefficients.webp)
*Coefficients de la régression logistique : la longueur signale un vrai billet, les marges un faux.*

![Clusters K-means face à la vraie nature des billets.](../../assets/img/P12/kmeans.webp)
*Clusters K-means face à la vraie nature des billets.*

![Les six dimensions selon la nature du billet.](../../assets/img/P12/boxplots.webp)
*Les six dimensions selon la nature du billet.*

![L'application en ligne de commande.](../../assets/img/P12/application.webp)
*L'application en ligne de commande.*

## Livrables

| Fichier | Contenu |
|---|---|
| [Silic_Muhamed_1_Notebook_analyse_112026.ipynb](Silic_Muhamed_1_Notebook_analyse_112026.ipynb) | Notebook d'analyse et de modélisation |
| [Silic_Muhamed_2_script_112026.py](Silic_Muhamed_2_script_112026.py) | Script de prédiction |
| [Silic_Muhamed_3_Presentation_112026.pdf](Silic_Muhamed_3_Presentation_112026.pdf) | Présentation (PDF) |
| [Silic_Muhamed_3_Presentation_112026.pptx](Silic_Muhamed_3_Presentation_112026.pptx) | Présentation (PowerPoint) |

[Retour au portfolio](../../README.md)
