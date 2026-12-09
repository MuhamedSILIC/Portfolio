# Projet 5 : Base de données immobilière

**Laplace Immo, projet DATA Immo** | Juillet 2025 | Master Data Analyst, OpenClassrooms

> Comment exploiter les ventes immobilières de 2020 pour aider les agences régionales à conseiller leurs clients ?

Création d'une base PostgreSQL normalisée à partir de trois sources (valeurs foncières, communes, référentiel géographique), puis douze requêtes sur le marché du premier semestre 2020 : volumes de ventes, prix au mètre carré par territoire et par taille de bien, communes les plus actives.

## Résultats clés

- **31 378** appartements vendus au 1er semestre 2020
- **3 745 €** prix moyen du m² d'une maison en Île-de-France
- **−12,4 %** prix au m² d'un 3 pièces par rapport à un 2 pièces

## Démarche

1. Dictionnaire de données avec règles de gestion
2. Schéma relationnel normalisé à cinq tables
3. Création de la base et chargement des données
4. Point de conformité RGPD
5. Douze requêtes métier (agrégats, FILTER, fenêtres, classements)

## Technologies et méthodes

SQL (PostgreSQL), Modélisation de données, RGPD

## Extraits SQL

**Évolution des ventes entre le T1 et le T2 2020**

```sql
SELECT
  COUNT(*) FILTER (WHERE date_mutation BETWEEN '2020-01-01' AND '2020-03-31') AS ventes_t1,
  COUNT(*) FILTER (WHERE date_mutation BETWEEN '2020-04-01' AND '2020-06-30') AS ventes_t2,
  ROUND((
    COUNT(*) FILTER (WHERE date_mutation BETWEEN '2020-04-01' AND '2020-06-30')
  - COUNT(*) FILTER (WHERE date_mutation BETWEEN '2020-01-01' AND '2020-03-31')
  ) * 100.0 / NULLIF(
    COUNT(*) FILTER (WHERE date_mutation BETWEEN '2020-01-01' AND '2020-03-31'), 0), 2
  ) AS taux_evolution_pourcent
FROM public.mutation;
```

Résultat : 16 776 ventes au T1, 17 393 au T2, soit +3,68 %.

**Prix moyen du m² d'une maison en Île-de-France**

```sql
SELECT ROUND(AVG(m.valeur_fonciere / b.surface_carree)::numeric, 2) AS prix_m2_moyen_maison_idf
FROM public.mutation m
JOIN public.bien b ON m.id_bien = b.id_bien
JOIN public.commune c ON b.com_code = c.com_code
JOIN public.departement d ON c.dep_code = d.dep_code
JOIN public.region r ON d.reg_code = r.reg_code
WHERE b.type_local = 'Maison'
  AND b.surface_carree > 0
  AND m.valeur_fonciere > 0
  AND r.reg_nom = 'Île-de-France';
```

Résultat : 3 745,09 € par mètre carré.

## Visuels

![Schéma relationnel normalisé.](../../assets/img/P5/schema.webp)
*Schéma relationnel normalisé.*

![Extrait du dictionnaire de données.](../../assets/img/P5/dictionnaire.webp)
*Extrait du dictionnaire de données.*

![Les dix départements où le mètre carré est le plus cher.](../../assets/img/P5/requete-prix-m2.webp)
*Les dix départements où le mètre carré est le plus cher.*

![Communes de plus de 10 000 habitants avec le plus de transactions pour 1 000 habitants.](../../assets/img/P5/requete-transactions.webp)
*Communes de plus de 10 000 habitants avec le plus de transactions pour 1 000 habitants.*

## Livrables

| Fichier | Contenu |
|---|---|
| [Silic_Muhamed_1_dictionnaire_de_donnees_072025.xlsx](Silic_Muhamed_1_dictionnaire_de_donnees_072025.xlsx) | Dictionnaire de données |
| [Silic_Muhamed_2_support_presentation_072025.pdf](Silic_Muhamed_2_support_presentation_072025.pdf) | Présentation et requêtes (PDF) |
| [Silic_Muhamed_2_support_presentation_072025.pptx](Silic_Muhamed_2_support_presentation_072025.pptx) | Présentation (PowerPoint) |

[Retour au portfolio](../../README.md)
