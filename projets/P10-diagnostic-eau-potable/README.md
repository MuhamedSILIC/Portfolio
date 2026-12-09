# Projet 10 : Diagnostic mondial de l'accès à l'eau potable

**DWFA, ONG spécialisée dans l'accès à l'eau** | Juin 2026 | Master Data Analyst, OpenClassrooms

> Quels pays cibler en priorité, et avec quel type d'intervention ?

Dashboard Power BI sur 181 pays de 2000 à 2017 (données OMS et FAO), cadré en amont par un document validé avec le commanditaire. Modèle en étoile avec table de dates en DAX, vues mondiale, régionale et pays, et visuels Python intégrés : KMeans pour répartir les pays entre les trois domaines d'intervention de l'ONG, Isolation Forest pour isoler les priorités, régression pour projeter 2030.

## Résultats clés

- **181** pays analysés
- **41 / 63 / 77** pays à équiper, moderniser, accompagner
- **5** pays prioritaires confirmés par Isolation Forest

## Démarche

1. Document de cadrage validé par le commanditaire
2. Modèle en étoile à cinq tables et table de dates DAX
3. Mesures DAX (TREATAS, REMOVEFILTERS, SWITCH)
4. Vues mondiale, régionale et fiche pays
5. Visuels Python : KMeans, Isolation Forest, projection 2030

## Technologies et méthodes

Power BI, DAX, Power Query, Python, scikit-learn, Modélisation de données, Machine learning

## Visuels

![Vue mondiale : mortalité, évolution et stabilité politique par région.](../../assets/img/P10/vue-mondiale.webp)
*Vue mondiale : mortalité, évolution et stabilité politique par région.*

![Classements régionaux : cinq pays cumulent accès le plus faible et mortalité la plus forte.](../../assets/img/P10/vue-regionale.webp)
*Classements régionaux : cinq pays cumulent accès le plus faible et mortalité la plus forte.*

![Répartition des 181 pays entre les trois domaines d'intervention (KMeans).](../../assets/img/P10/kmeans-domaines.webp)
*Répartition des 181 pays entre les trois domaines d'intervention (KMeans).*

![Pays prioritaires (Isolation Forest) et projection 2030.](../../assets/img/P10/python-isolation-forest.webp)
*Pays prioritaires (Isolation Forest) et projection 2030.*

![Fiche pays : l'exemple de l'Éthiopie.](../../assets/img/P10/fiche-pays.webp)
*Fiche pays : l'exemple de l'Éthiopie.*

## Livrables

| Fichier | Contenu |
|---|---|
| [Silic_Muhamed_2_dashboard_062026.pbix](Silic_Muhamed_2_dashboard_062026.pbix) | Rapport Power BI (.pbix) |
| [Silic_Muhamed_1_presentation_062026.pdf](Silic_Muhamed_1_presentation_062026.pdf) | Présentation (PDF) |
| [Silic_Muhamed_1_presentation_062026.pptx](Silic_Muhamed_1_presentation_062026.pptx) | Présentation (PowerPoint) |

[Retour au portfolio](../../README.md)
