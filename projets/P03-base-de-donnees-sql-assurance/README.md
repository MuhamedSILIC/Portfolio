# Projet 3 : Base de données et requêtes SQL pour un assureur

**Assureur habitation souhaitant mieux connaître son marché** | Avril 2025 | Master Data Analyst, OpenClassrooms

> Comment structurer les contrats et le référentiel géographique pour répondre rapidement aux questions du métier ?

Conception d'une base PostgreSQL de bout en bout : dictionnaire de données, schéma relationnel, script de création avec contraintes d'intégrité, import contrôlé puis douze requêtes d'analyse sur les cotisations, les surfaces et la répartition géographique des contrats.

## Résultats clés

- **30 335** contrats chargés
- **38 916** communes après nettoyage
- **12** requêtes d'analyse

## Démarche

1. Exploration des deux jeux de données et dictionnaire des données
2. Schéma relationnel corrigé sous dbdiagram.io
3. Script SQL de création (clés primaires, clé étrangère, ON DELETE CASCADE)
4. Nettoyage et import, contrôle du nombre de lignes
5. Douze requêtes d'analyse documentées avec leurs résultats

## Technologies et méthodes

SQL (PostgreSQL), Modélisation de données, Nettoyage et qualité

## Extraits SQL

**Top 10 des départements par cotisation moyenne**

```sql
SELECT c.dep_code,
       ROUND(AVG(ct.prix_cotisation_mensuel), 2) AS moyenne_cotisation
FROM Contrat ct
JOIN Commune c ON ct.code_dep_code_co = c.code_dep_code_co
GROUP BY c.dep_code
ORDER BY moyenne_cotisation DESC
LIMIT 10;
```

Résultat : Paris (75) arrive en tête avec 36,40 € de cotisation mensuelle moyenne.

## Visuels

![Schéma relationnel : communes et contrats reliés par une clé étrangère.](../../assets/img/P3/schema.webp)
*Schéma relationnel : communes et contrats reliés par une clé étrangère.*

![Extrait du dictionnaire des données.](../../assets/img/P3/dictionnaire.webp)
*Extrait du dictionnaire des données.*

![Requêtes et résultats dans pgAdmin 4.](../../assets/img/P3/requetes.webp)
*Requêtes et résultats dans pgAdmin 4.*

## Livrables

| Fichier | Contenu |
|---|---|
| [Silic_Muhamed_1_Document_Technique_042025.pdf](Silic_Muhamed_1_Document_Technique_042025.pdf) | Document technique (dictionnaire, schéma, script SQL) |
| [Silic_Muhamed_2_Liste_Analyses_042025.pdf](Silic_Muhamed_2_Liste_Analyses_042025.pdf) | Liste des requêtes et résultats |
| [Silic_Muhamed_3_Methodologie_042025.pdf](Silic_Muhamed_3_Methodologie_042025.pdf) | Présentation méthodologique |

[Retour au portfolio](../../README.md)
