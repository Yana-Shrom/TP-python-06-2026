CRITIQUES = [
    # Avis POSITIFS
    ("Ce produit est excellent! Vraiment satisfait de mon achat.", "Positif"),
    ("Superbe qualité et livraison rapide. Je recommande vivement!", "Positif"),
    ("Parfait! Correspond exactement à mes attentes.", "Positif"),
    ("J'adore ce produit! Meilleur investissement jamais fait.", "Positif"),
    ("Très bonne qualité, rapport qualité-prix imbattable.", "Positif"),
    ("Service client efficace et produit de très bonne qualité.", "Positif"),
    ("Un produit formidable! Je suis très heureux de cet achat.", "Positif"),
    ("Exceptionnel! Dépasse toutes mes attentes.", "Positif"),
    ("Magnifique, je vais acheter à nouveau", "Positif"),
    ("Produit de haute qualité, vraiment satisfait!", "Positif"),
    ("Excellent rapport qualité prix, très content", "Positif"),
    ("Merveilleuse expérience d'achat, merci beaucoup!", "Positif"),
    ("Génial! Reçu rapidement et en parfait état.", "Positif"),
    ("J'aime beaucoup ce produit, il est super!", "Positif"),
    ("Incroyable! Bien meilleur que prévu.", "Positif"),
    ("C'est très bien", "Positif"),
    ("Magnifique, je vais acheter à nouveau", "Positif"),
    ("Magnifique, je vais acheter à nouveau", "Positif"),
    ("Magnifique, je vais acheter à nouveau", "Positif"),
    ("Magnifique, je vais acheter à nouveau", "Positif"),
    ("Magnifique, je vais acheter à nouveau", "Positif"),
    ("Magnifique, je vais acheter à nouveau", "Positif"),
    ("Magnifique, je vais acheter à nouveau", "Positif"),
    ("Magnifique, je vais acheter à nouveau", "Positif"),
    
    # Avis NÉGATIFS
    ("Très déçu. Qualité médiocre et livraison lente.", "Négatif"),
    ("Produit cassé à la réception. Très mauvaise expérience.", "Négatif"),
    ("Nul! Argent gaspillé, ne pas acheter.", "Négatif"),
    ("Horrible! C'est du gaspillage de temps et d'argent.", "Négatif"),
    ("Qualité abominable, je ne recommande pas.", "Négatif"),
    ("Pire achat jamais fait. Complètement inutile.", "Négatif"),
    ("Décevant et cher pour cette qualité pitoyable.", "Négatif"),
    ("Arnaque! Pas du tout conforme à la description.", "Négatif"),
    ("Catastrophe! Produit défectueux et support client inexistant.", "Négatif"),
    ("Très mauvais. Qualité inférieure à mes attentes.", "Négatif"),
    ("Détestable, j'aurais aimé ne pas acheter cela.", "Négatif"),
    ("Terrible expérience, produit de mauvaise qualité.", "Négatif"),
    ("Dégueulasse! Service client ignoble également.", "Négatif"),
    ("Odieux, j'ai jetés mon argent par la fenêtre.", "Négatif"),
    ("Innommable! Ne l'achetez sous aucun prétexte.", "Négatif"),
]

def charger_critiques():
    textes = [critique[0] for critique in CRITIQUES]
    labels = [critique[1] for critique in CRITIQUES]
    return textes, labels
