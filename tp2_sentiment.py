import re
import pickle
import os

from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split

from data import charger_critiques


MODEL_PATH = "sentiment_model.pkl"

STOP_WORDS = ['le', 'la', 'de', 'et', 'un', 'une', 'des', 'à', 'au', 'par']
NEGATIONS  = {"pas", "ne", "jamais", "rien", "plus", "aucun", "sans", "ni"}



def gerer_negation(texte):
    mots = texte.lower().split()
    resultat = []
    en_negation = False

    for mot in mots:
        
        motX = re.sub(r'[^\w]', '', mot)

        if motX in NEGATIONS:
            en_negation = True
            resultat.append(mot)
        elif en_negation:
            resultat.append(f"NEG_{mot}")
            en_negation = False
        else:
            resultat.append(mot)

    return " ".join(resultat)


class NegationHandler(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        return self

    def transform(self, X):
        return [gerer_negation(texte) for texte in X]



def creer_pipeline():
    return Pipeline([
        ('negation', NegationHandler()),
        ('tfidf', TfidfVectorizer(
            lowercase=True,
            stop_words=STOP_WORDS,
            max_features=1000,
            ngram_range=(1, 3),
        )),
        ('classifier',  MultinomialNB()),
    ])


def sauvegarder(pipeline, path=MODEL_PATH):
    with open(path, 'wb') as f:
        pickle.dump(pipeline, f)


def charger(path=MODEL_PATH):
    if not os.path.exists(path):
        return None
    with open(path, 'rb') as f:
        return pickle.load(f)


def predire(pipeline, textes):
    if isinstance(textes, str):
        textes = [textes]

    predictions  = pipeline.predict(textes)
    probabilites = pipeline.predict_proba(textes)
    classes      = pipeline.classes_

    return [
        {
            "texte":        t,
            "sentiment":    pred,
            "probabilites": dict(zip(classes, proba)),
        }
        for t, pred, proba in zip(textes, predictions, probabilites)
    ]


def label_confiance(score):
    if score >= 0.80:
        return "très sûr"
    elif score >= 0.65:
        return "assez sûr"
    elif score >= 0.50:
        return "pas très sûr"
    else:
        return "à moitié sûr"


def afficher_resultats(resultats):
    print("  RÉSULTATS DE L'ANALYSE DE SENTIMENT :")

    for i, r in enumerate(resultats, 1):
        sentiment = r["sentiment"]
        score     = r["probabilites"][sentiment]
        confiance = label_confiance(score)

        print(f"\n  {i}) \"{r['texte']}\"")
        print(f"      {sentiment.upper()} - {confiance}")
        print(f"      {score:.0%}")

        if score < 0.65:
            autre = [k for k in r["probabilites"] if k != sentiment][0]
            autre_score = r["probabilites"][autre]
            print(f"      Attention : {autre} à {autre_score:.0%} aussi - phrase ambiguë")



def main():

    X, y = charger_critiques()

    print("\nSplit train/test 80-20...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    print("\nEntraînement...")
    pipeline = creer_pipeline()
    pipeline.fit(X_train, y_train)

    print("\nÉvaluation...")
    accuracy = pipeline.score(X_test, y_test)
    print(f"    Accuracy : {accuracy:.2%}")

    print("\nSauvegarde...")
    sauvegarder(pipeline)
    print(f"    Modèle sauvegardé : {MODEL_PATH}")

    print("\nPrédictions...")
    
    avis_test = [
        "Ce n'est pas si mal que ça",
        "Horrible, qualité nulle et mauvais service.",
        "Moyen, rien d'extraordinaire",
        "Ce produit est excellent mais finalement très déçu",
        "Je pensais que c'était nul mais en fait c'est bien",
        "Pas mal mais je ne recommande pas vraiment",
        "bien",
        "chien",
        "Magnifique"
    ]

    resultats = predire(pipeline, avis_test)
    afficher_resultats(resultats)


if __name__ == "__main__":
    main()