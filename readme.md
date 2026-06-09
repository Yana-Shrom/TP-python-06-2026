<h1>TP2</h1>

J'ai construit un pipeline de classification de sentiment en deux temps. D'abord un prétraitement avec NegationHandler, qui préfixe les mots défini dans la listes de mot de négation comme "pas".
Ce qui fait que "pas bien" devient "NEG_bien" pour que le modèle ne confonde pas. Ensuite un TF-IDF avec ngrams jusqu'à 3 pour capturer les expressions multi-mots, couplé à un Naive Bayes. J'ai fait le choix d'encapsuler tout ça dans un Pipeline sklearn pour garantir que les mêmes transformations s'appliquent aussi bien à l'entraînement qu'à la prédiction.

En gros, le code fait un découpage de l'entrée par mot(et aussi multi-mots...ngram1-3)
ensuite avec TF-IDF un poid est donné à ces mots en fonction du nombre d'apparition dans le jeu de données et en fonction de son enchainement consécutif, par exemple :

"C'est très bien, l'ergonomie est incroyablement bien", <em>Positif</em><br />
"Un peu lent, ça pourrait être bien mieux", <em>Négatif</em><br />
"Super", <em>Positif</em><br />

Ici "bien" aura un poid plus faible car il apparait dans plusieurs avis à la fois positifs comme négatifs. Le TF-IDF considère donc qu'il n'est pas un bon indicateur de sentiment, puisqu'il ne permet pas de distinguer les deux classes.

<h1>TP1</h1>

Pour ce TP, L'idée était que l'utilisateur puisse décrire son dessin en langage naturel, comme il le ferait à l'oral. J'ai donc construit un parser basé sur des règles et des dictionnaires, je fait un peu comme de la Tokenization..., le programme reconnaît les nombres, les formes et les couleurs, et en déduit quoi dessiner. Le vrai défi était de rendre le parser tolérant aux variations de formulation "triangles" vs "triangle", chiffres en lettres ou en chiffres.


