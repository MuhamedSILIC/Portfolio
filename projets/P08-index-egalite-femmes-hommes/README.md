# Projet 8 : Index de l'égalité femmes-hommes

**Entreprise de 256 salariés soumise à l'Index égalité** | Janvier 2026 | Master Data Analyst, OpenClassrooms

> Quel est le score de l'entreprise sur les cinq indicateurs réglementaires de l'Index égalité professionnelle ?

Workflow KNIME qui joint trois fichiers RH, anonymise les données (noms, téléphones, situation familiale supprimés, âges remplacés par des tranches) puis calcule les cinq indicateurs officiels. L'entreprise obtient 93 points sur 100 ; le seul point faible est la parité parmi les vingt plus hautes rémunérations.

## Résultats clés

- **93 / 100** score à l'Index égalité
- **2,15 %** écart de rémunération moyen
- **22 / 22** promotions femmes / hommes

## Démarche

1. Jointure des trois fichiers RH
2. Minimisation des données personnelles (RGPD)
3. Calcul des promotions, rémunérations et augmentations par genre et tranche d'âge
4. Augmentations au retour de congé maternité
5. Barème officiel et score global

## Technologies et méthodes

KNIME, Nettoyage et qualité, RGPD

## Visuels

![Workflow KNIME de préparation et de calcul.](../../assets/img/P8/workflow-knime.webp)
*Workflow KNIME de préparation et de calcul.*

![Score par indicateur.](../../assets/img/P8/score.webp)
*Score par indicateur.*

![Salaire moyen par genre et tranche d'âge.](../../assets/img/P8/remuneration.webp)
*Salaire moyen par genre et tranche d'âge.*

![Promotions par genre et tranche d'âge.](../../assets/img/P8/promotions.webp)
*Promotions par genre et tranche d'âge.*

## Livrables

| Fichier | Contenu |
|---|---|
| [SILIC_Muhamed_1_workflow_knime.knwf](SILIC_Muhamed_1_workflow_knime.knwf) | Workflow KNIME (.knwf) |
| [SILIC_Muhamed_2_fichiercsv.csv](SILIC_Muhamed_2_fichiercsv.csv) | Fichier anonymisé (CSV) |
| [Silic_Muhamed_3_Fichier_Presentation.pdf](Silic_Muhamed_3_Fichier_Presentation.pdf) | Présentation (PDF) |
| [Silic_Muhamed_3_Fichier_Presentation.pptx](Silic_Muhamed_3_Fichier_Presentation.pptx) | Présentation (PowerPoint) |

[Retour au portfolio](../../README.md)
