#!/usr/bin/env python3
"""
Application de détection de faux billets — ONCFM
Auteur : SILIC Muhamed

Charge le modèle entraîné (pipeline : imputation -> standardisation -> régression logistique)
et prédit la nature d'un ou plusieurs billets à partir de leurs 6 dimensions géométriques.

Utilisation :
    # Un fichier CSV (format billets_production.csv, séparateur , ou ; détecté automatiquement)
    python detection_billets.py --csv billets_production.csv
    python detection_billets.py --csv billets_production.csv --sortie resultats.csv

    # Les 6 valeurs d'un billet, dans l'ordre :
    # diagonal height_left height_right margin_low margin_up length
    python detection_billets.py --valeurs 171.81 104.86 104.95 4.52 2.89 112.83

    # Mode interactif (saisie guidée)
    python detection_billets.py

    # (Ré)entraîner le modèle sur cette machine à partir des données étiquetées
    python detection_billets.py --entrainer billets.csv

Options :
    --modele  chemin du fichier .joblib (défaut : modele_detection_billets.joblib à côté du script)
    --seuil   probabilité d'être vrai minimale pour déclarer un billet vrai (défaut : 0.5)
              ex. --seuil 0.8 : un billet n'est déclaré vrai que s'il l'est à 80 % au moins
    --binaire n'affiche que la sortie binaire (1 = vrai billet, 0 = faux billet)
"""

import argparse
import os
import sys

import warnings

import joblib
import numpy as np
import pandas as pd
import sklearn

FEATURES = ["diagonal", "height_left", "height_right", "margin_low", "margin_up", "length"]
DEFAULT_MODEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "modele_detection_billets.joblib")


def entrainer_modele(chemin_donnees, chemin_modele):
    """Entraîne le pipeline retenu (imputation -> standardisation -> régression logistique)
    sur les données étiquetées, avec la version de scikit-learn installée sur cette machine."""
    from sklearn.experimental import enable_iterative_imputer  # noqa: F401
    from sklearn.impute import IterativeImputer
    from sklearn.linear_model import LinearRegression, LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    df = lire_csv(chemin_donnees, FEATURES + ["is_genuine"])
    X = df[FEATURES]
    y = (~df["is_genuine"].astype(bool)).astype(int)  # 1 = faux billet

    pipeline = make_pipeline(
        IterativeImputer(estimator=LinearRegression(), random_state=42),
        StandardScaler(),
        LogisticRegression(C=1, max_iter=1000, random_state=42),
    ).fit(X, y)

    joblib.dump({
        "pipeline": pipeline,
        "features": FEATURES,
        "positive_label": "faux billet (1)",
        "model_name": "Régression logistique",
        "sklearn_version": sklearn.__version__,
    }, chemin_modele)
    print(f"✅ Modèle entraîné sur {len(df)} billets ({int(y.sum())} faux) "
          f"avec scikit-learn {sklearn.__version__}")
    print(f"   Sauvegardé dans : {chemin_modele}")


def charger_modele(chemin):
    if not os.path.exists(chemin):
        sys.exit(f"❌ Modèle introuvable : {chemin}\n"
                 f"   Générez-le avec : python detection_billets.py --entrainer billets.csv")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        bundle = joblib.load(chemin)
    version_modele = bundle.get("sklearn_version")
    if version_modele and version_modele != sklearn.__version__:
        sys.exit(f"❌ Le modèle a été créé avec scikit-learn {version_modele}, "
                 f"mais cette machine utilise la version {sklearn.__version__}.\n"
                 f"   Réentraînez-le ici avec : python detection_billets.py --entrainer billets.csv")
    return bundle["pipeline"], bundle.get("features", FEATURES)


def lire_csv(chemin, features):
    if not os.path.exists(chemin):
        sys.exit(f"❌ Fichier introuvable : {chemin}")
    df = pd.read_csv(chemin, sep=None, engine="python")  # détecte , ou ;
    df.columns = df.columns.str.strip()
    manquantes = [c for c in features if c not in df.columns]
    if manquantes:
        sys.exit(f"❌ Colonnes manquantes dans le CSV : {manquantes}\n   Colonnes attendues : {features}")
    return df


def predire(pipeline, X, seuil):
    proba_faux = pipeline.predict_proba(X)[:, 1]      # le modèle est entraîné avec 1 = faux billet
    proba_vrai = 1 - proba_faux                        # probabilité d'être un vrai billet
    est_vrai = (proba_vrai > seuil).astype(int)        # sortie binaire : 1 = vrai, 0 = faux
    return est_vrai, proba_vrai


def saisie_interactive():
    print("Saisie des dimensions du billet (en mm) :")
    valeurs = []
    for f in FEATURES:
        while True:
            try:
                valeurs.append(float(input(f"  {f} : ").replace(",", ".")))
                break
            except ValueError:
                print("   Valeur numérique attendue.")
    return valeurs


def main():
    p = argparse.ArgumentParser(description="Détection de faux billets (ONCFM)")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--csv", help="chemin d'un fichier CSV contenant plusieurs billets")
    g.add_argument("--entrainer", metavar="CSV_ETIQUETE",
                   help="(ré)entraîne le modèle à partir d'un CSV étiqueté (ex. billets.csv)")
    g.add_argument("--valeurs", nargs=6, type=float, metavar=("DIAG", "H_LEFT", "H_RIGHT", "M_LOW", "M_UP", "LENGTH"),
                   help="les 6 dimensions d'un billet")
    p.add_argument("--modele", default=DEFAULT_MODEL, help="chemin du modèle .joblib")
    p.add_argument("--seuil", type=float, default=0.5, help="probabilité minimale d'être vrai pour déclarer un billet vrai (défaut 0.5)")
    p.add_argument("--sortie", help="chemin CSV où enregistrer les résultats")
    p.add_argument("--binaire", action="store_true", help="n'affiche que 1 (vrai) / 0 (faux)")
    args = p.parse_args()

    if not 0 < args.seuil < 1:
        sys.exit("❌ Le seuil doit être compris entre 0 et 1.")

    if args.entrainer:
        entrainer_modele(args.entrainer, args.modele)
        return

    pipeline, features = charger_modele(args.modele)

    if args.csv:
        df = lire_csv(args.csv, features)
    else:
        valeurs = args.valeurs if args.valeurs else saisie_interactive()
        df = pd.DataFrame([valeurs], columns=features)

    est_vrai, proba_vrai = predire(pipeline, df[features], args.seuil)

    if args.binaire:
        print("\n".join(map(str, est_vrai)))
        return

    res = df.copy()
    res["proba_vrai"] = proba_vrai.round(4)
    res["% vrai"] = [f"{p * 100:.2f} %".replace(".", ",") for p in proba_vrai]
    res["is_genuine"] = est_vrai.astype(bool)
    res["prediction"] = np.where(est_vrai == 1, "Vrai billet", "FAUX BILLET")

    id_col = "id" if "id" in res.columns else None
    cols = ([id_col] if id_col else []) + ["prediction", "% vrai"]
    print(f"\nRésultats (billet déclaré vrai si probabilité d'être vrai > {args.seuil * 100:.0f} %) :\n")
    print(res[cols].to_string(index=id_col is None))
    n_faux = int((est_vrai == 0).sum())
    print(f"\nTotal : {len(res)} billet(s) — {len(res) - n_faux} vrai(s), {n_faux} faux.")

    if args.sortie:
        res.to_csv(args.sortie, index=False)
        print(f"✅ Résultats enregistrés dans {args.sortie}")


if __name__ == "__main__":
    main()
