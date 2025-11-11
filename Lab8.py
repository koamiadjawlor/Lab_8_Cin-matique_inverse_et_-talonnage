#Ce code a été élaboré avec l'assistance de Grok, une intelligence artificielle développée par xAI

# Date de génération : 10 novembre 2025
# Outil : Grok (xAI) – https://grok.x.ai


import math

def cinematique_inverse(Ax, Ay, Cx, Cy, La, Lb):
    # (1) Distance AC
    AC = math.sqrt((Ax - Cx)**2 + (Ay - Cy)**2)

    # (2) Distance A_baseC (projection sur l'axe horizontal)
    A_baseC = math.sqrt((Ax - Cx)**2 + Cy**2)

    # (3) Angle BAC via loi des cosinus
    try:
        angle_BAC = math.acos((La**2 + AC**2 - Lb**2) / (2 * La * AC))
    except ValueError:
        return "Erreur : valeurs invalides pour calculer angle_BAC"

    # (4) Angle ACB via loi des sinus
    try:
        angle_ACB = math.asin((La * math.sin(angle_BAC)) / Lb)
    except ValueError:
        return "Erreur : valeurs invalides pour calculer angle_ACB"

    # (5) Angle YAC via loi des cosinus
    try:
        angle_YAC = math.acos((Ay**2 + AC**2 - A_baseC**2) / (2 * Ay * AC))
    except ValueError:
        return "Erreur : valeurs invalides pour calculer angle_YAC"

    # (6) α = angle_BAC + angle_YAC
    alpha_rad = angle_BAC + angle_YAC
    alpha_deg = math.degrees(alpha_rad)

    # (7) β = angle_BAC + angle_ACB
    beta_rad = angle_BAC + angle_ACB
    beta_deg = math.degrees(beta_rad)

    return alpha_deg, beta_deg

alpha, beta = cinematique_inverse(Ax=10, Ay=20, Cx=30, Cy=5, La=25, Lb=40)
print(f"Angle α : {alpha:.2f}°")
print(f"Angle β : {beta:.2f}°")

