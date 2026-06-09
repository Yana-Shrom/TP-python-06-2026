import re
import turtle

FORMES = {
    "cercle":   "cercle",
    "cercles":  "cercle",
    "triangle": "triangle",
    "triangles":"triangle",
    "carré":    "carre",
    "carrés":   "carre",
    "carre":    "carre",
    "carres":   "carre",
}

COULEURS = {
    "rouge":    "red",
    "bleu":     "blue",
    "vert":     "green",
    "verte":    "green",
    "jaune":    "yellow",
    "orange":   "orange",
    "violet":   "purple",
    "noir":     "black",
    "blanc":    "white",
    "rose":     "pink",
}

NOMBRES = {
    "un": 1, "une": 1, "deux": 2, "trois": 3,
    "quatre": 4, "cinq": 5, "six": 6,
    "1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6,
}

def parser_demande(texte):
    texte = texte.lower().strip()
    formes_demandees = []

    pattern = r'(\w+)\s+(\w+)(?:\s+(\w+))?'
    tokens = texte.replace(",", " ").replace("et", " ").split()

    i = 0
    while i < len(tokens):
        token = tokens[i]

        if token in NOMBRES:
            quantite = NOMBRES[token]
            i += 1

            if i >= len(tokens):
                break

            forme = FORMES.get(tokens[i])
            if not forme:
                i += 1
                continue
            i += 1

            couleur = "black"
            if i < len(tokens) and tokens[i] in COULEURS:
                couleur = COULEURS[tokens[i]]
                i += 1

            formes_demandees.append((quantite, forme, couleur))

        elif token in FORMES:
            forme = FORMES[token]
            i += 1

            couleur = "black"
            if i < len(tokens) and tokens[i] in COULEURS:
                couleur = COULEURS[tokens[i]]
                i += 1

            formes_demandees.append((1, forme, couleur))

        else:
            i += 1

    return formes_demandees


import random

screen = None
t = None

def init_turtle():
    global screen, t
    screen = turtle.Screen()
    screen.setup(900, 650)
    screen.bgcolor("#f8f8f8")
    screen.title("TP1 - Formes géométriques")
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()

def position_aleatoire():
    x = random.randint(-350, 300)
    y = random.randint(-250, 250)
    return x, y

def draw_circle(x, y, radius, color):
    t.penup()
    t.goto(x, y - radius)
    t.pendown()
    t.fillcolor(color)
    t.pencolor(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

def draw_triangle(x, y, size, color):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.fillcolor(color)
    t.pencolor(color)
    t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    t.end_fill()

def draw_square(x, y, size, color):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.fillcolor(color)
    t.pencolor(color)
    t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.left(90)
    t.end_fill()

DESSINEURS = {
    "cercle":   lambda x, y, c: draw_circle(x, y, 50, c),
    "triangle": lambda x, y, c: draw_triangle(x, y, 100, c),
    "carre":    lambda x, y, c: draw_square(x, y, 80, c),
}

def dessiner(formes_demandees):
    for quantite, forme, couleur in formes_demandees:
        dessinateur = DESSINEURS.get(forme)
        if not dessinateur:
            continue
        for _ in range(quantite):
            x, y = position_aleatoire()
            dessinateur(x, y, couleur)



def main():
    print("\nFormes disponibles : cercle, triangle, carré")
    print("Couleurs           : rouge, bleu, vert, jaune, orange, violet, noir, rose")
    print("\nExemples de saisie :")
    print("  trois triangles rouges et deux cercles bleus")
    print("  un carré jaune cinq cercles verts")
    print("  3 triangles rouge un bleu un vert deux cercles rouge\n")

    saisie = input("Décris ton dessin : ").strip()

    if not saisie:
        print("Rien saisi, au revoir.")
        return

    formes = parser_demande(saisie)

    if not formes:
        print("\nJe n'ai pas compris la demande.")
        print("   Assure-toi d'utiliser les mots listés ci-dessus.")
        return

    print("\nJ'ai compris :")
    for quantite, forme, couleur in formes:
        coul_fr = [k for k, v in COULEURS.items() if v == couleur][0]
        print(f"   - {quantite} {forme}(s) {coul_fr}")

    init_turtle()
    dessiner(formes)

    print("\nDessin terminé !")
    turtle.done()


if __name__ == "__main__":
    main()
