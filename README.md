# Portfolio data analyst : Muhamed Silic

Onze projets réalisés pendant le Master Data Analyst d'OpenClassrooms (titre RNCP niveau 7), de mars 2025 à novembre 2026, en parallèle d'une alternance chez Deliverup à Dijon.

Le site (`index.html`) prend la forme d'un rapport de compétences interactif façon Power BI : segments de filtre, cartes KPI, camembert des projets, matrice compétences × projets, tableau triable et une page de détail par projet (résumé, graphique, démarche, visuels, livrables).

**Voir le site :** `https://<votre-pseudo>.github.io/<nom-du-depot>/` (une fois GitHub Pages activé, voir plus bas)

## Projets

| N° | Date | Projet | Technologies |
|---|---|---|---|
| 12 | Novembre 2026 | [Détection automatique de faux billets](projets/P12-detection-faux-billets/) | Python, pandas, Matplotlib, Seaborn, Plotly, scikit-learn, SciPy, statsmodels, Statistiques et tests, Machine learning |
| 11 | Septembre 2026 | [Étude de marché pour l'export de volaille](projets/P11-etude-de-marche-export/) | Python, pandas, Matplotlib, Seaborn, Plotly, scikit-learn, SciPy, statsmodels, Nettoyage et qualité, Machine learning |
| 10 | Juin 2026 | [Diagnostic mondial de l'accès à l'eau potable](projets/P10-diagnostic-eau-potable/) | Power BI, DAX, Power Query, Python, scikit-learn, Modélisation de données, Machine learning |
| 9 | Avril 2026 | [Analyse des ventes d'une librairie en ligne](projets/P09-analyse-ventes-librairie/) | Python, pandas, Matplotlib, Seaborn, Plotly, SciPy, statsmodels, Statistiques et tests, Nettoyage et qualité |
| 8 | Janvier 2026 | [Index de l'égalité femmes-hommes](projets/P08-index-egalite-femmes-hommes/) | KNIME, Nettoyage et qualité, RGPD |
| 7 | Novembre 2025 | [Tableau de bord de pilotage de projets](projets/P07-dashboard-pilotage-projets/) | Power BI, DAX, Power Query, Modélisation de données |
| 6 | Septembre 2025 | [Gestion des données d'une boutique en ligne](projets/P06-gestion-donnees-boutique/) | Python, pandas, Matplotlib, Seaborn, Plotly, Nettoyage et qualité, Statistiques et tests |
| 5 | Juillet 2025 | [Base de données immobilière](projets/P05-base-de-donnees-immobiliere/) | SQL (PostgreSQL), Modélisation de données, RGPD |
| 4 | Mai 2025 | [Étude de santé publique sur la sous-nutrition](projets/P04-etude-sante-publique-fao/) | Python, pandas, Matplotlib, Seaborn, Plotly, Nettoyage et qualité, RGPD |
| 3 | Avril 2025 | [Base de données et requêtes SQL pour un assureur](projets/P03-base-de-donnees-sql-assurance/) | SQL (PostgreSQL), Modélisation de données, Nettoyage et qualité |
| 2 | Mars 2025 | [Analyse des ventes d'un e-commerce](projets/P02-analyse-ventes-ecommerce/) | Tableur, Nettoyage et qualité |

## Organisation du dépôt

```
index.html            site vitrine (une seule page, sans dépendance)
assets/img/           visuels extraits des livrables
projets/Pxx-.../      livrables de chaque projet + README
```

## Mise en ligne avec GitHub Pages

1. Créer un dépôt public et y pousser le contenu de ce dossier (le fichier `.nojekyll` inclus).
2. Dans le dépôt : **Settings > Pages > Build and deployment**, source **Deploy from a branch**, branche `main`, dossier `/ (root)`.
3. Le site est publié à l'adresse `https://<votre-pseudo>.github.io/<nom-du-depot>/` après une à deux minutes.

Sur GitHub Pages, le site détecte automatiquement le pseudo et le dépôt : les notebooks, scripts et PDF s'ouvrent dans la vue GitHub, les fichiers Power BI, KNIME, Excel et PowerPoint se téléchargent.

Pour ajouter un lien LinkedIn ou une adresse e-mail en pied de page, renseigner les champs `linkedin` et `email` du bloc `profile` dans le JSON en bas de `index.html`.
