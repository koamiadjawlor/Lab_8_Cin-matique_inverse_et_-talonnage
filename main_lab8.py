#Ce code a été élaboré avec l'assistance de Grok, une intelligence artificielle développée par xAI

# Date de génération : 10 novembre 2025
# Outil : Grok (xAI) – https://grok.x.ai

#ce code est le fichier principal pour le laboratoire 8 qui contient : 
# les fonctions de cinématique inverse (cinématiques_inverses), 
# de calibration (configuration_calibration)  et d'envoi des angles aux servos avec compensation d'erreur (envoyer_angles_compenses).



# main_lab8.py
import math
from machine import Pin, PWM

# === CONFIGURATION MATÉRIELLE ===
L1 = 100.0          # mm (à mesurer précisément !)
L2 = 100.0          # mm
BASE_X = 50.0       # mm (base à 50 mm à gauche du papier)

servo_epaule = PWM(Pin(0))
servo_coude = PWM(Pin(1))
servo_epaule.freq(50)
servo_coude.freq(50)

CALIBRATION_FILE = "calibration_données_01.txt"

# === FONCTION CORRIGÉE : angle → duty_u16 ===
def angle_to_duty(angle_deg):
    pulse_width_us = 500 + (2000 * angle_deg / 180)
    return int((pulse_width_us / 20000) * 65535)



# === CINÉMATIQUE INVERSE ===
def cinematique_inverse(x, y):
    dx = x + BASE_X
    dy = y
    r = math.hypot(dx, dy) #type:ignore
    
    if r > L1 + L2 or r < abs(L1 - L2):
        raise ValueError(f"Position ({x}, {y}) hors d'atteinte (r={r:.1f} mm)")
    
    # Loi des cosinus
    cos_gamma = (L1**2 + r**2 - L2**2) / (2 * L1 * r)
    cos_gamma = max(min(cos_gamma, 1.0), -1.0)
    gamma = math.acos(cos_gamma)
    
    theta = math.atan2(dy, dx)
    alpha = theta - gamma
    beta = math.pi - math.acos((L1**2 + L2**2 - r**2) / (2 * L1 * L2))
    
    return alpha, beta

# === LECTURE CALIBRATION ===
def configuration_calibration(filename=CALIBRATION_FILE):
    errors_epaule = {}
    errors_coude = {}
    current = None
    
    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                if "épaule" in line.lower(): current = "epaule"
                elif "coude" in line.lower(): current = "coude"
                continue
            try:
                desire, reel = map(float, line.split(','))
                erreur = reel - desire
                if current == "epaule":
                    errors_epaule[desire] = erreur
                elif current == "coude":
                    errors_coude[desire] = erreur
            except:
                pass
    return errors_epaule, errors_coude

# === INTERPOLATION D'ERREUR ===
def interpoler_erreur(table, angle):
    if angle in table:
        return table[angle]
    inf = max((k for k in table.keys() if k <= angle), default=None)
    sup = min((k for k in table.keys() if k >= angle), default=None)
    if inf is None: return table[sup]
    if sup is None: return table[inf]
    if inf == sup: return table[inf]
    return table[inf] + (table[sup] - table[inf]) * (angle - inf) / (sup - inf)

# === ENVOI ANGLES COMPENSÉS (FONCTION PRINCIPALE) ===
def envoyer_angles_compenses(x, y, table_epaule=None, table_coude=None):
    alpha_rad, beta_rad = cinematique_inverse(x, y)
    alpha_deg = math.degrees(alpha_rad)
    beta_deg = math.degrees(beta_rad)
    
    # Conversion montage mécanique (inversion typique)
    servo_alpha = 90 - alpha_deg
    servo_beta = 90 - beta_deg
    
    # Compensation calibration
    if table_epaule:
        servo_alpha += interpoler_erreur(table_epaule, servo_alpha)
    if table_coude:
        servo_beta += interpoler_erreur(table_coude, servo_beta)
    
    # Sécurité
    servo_alpha = max(0, min(180, servo_alpha))
    servo_beta = max(0, min(180, servo_beta))
    
    # Envoi PWM
    servo_epaule.duty_u16(angle_to_duty(servo_alpha))
    servo_coude.duty_u16(angle_to_duty(servo_beta))
    
    return servo_alpha, servo_beta

# === TEST COMPARATIF : CERCLE ===
def test_cercle_comparatif():
    print("Cercle SANS calibration...")
    for i in range(0, 360, 30):
        x = 40 * math.cos(math.radians(i))
        y = 40 * math.sin(math.radians(i))
        alpha, beta = cinematique_inverse(x, y)
        a = max(0, min(180, 90 - math.degrees(alpha)))
        b = max(0, min(180, 90 - math.degrees(beta)))
        servo_epaule.duty_u16(angle_to_duty(a))
        servo_coude.duty_u16(angle_to_duty(b))
        sleep(0.5) #type:ignore
    
    sleep(2) #type:ignore
    err_e, err_c = configuration_calibration()
    print("Cercle AVEC calibration...")
    for i in range(0, 360, 30):
        x = 40 * math.cos(math.radians(i))
        y = 40 * math.sin(math.radians(i))
        envoyer_angles_compenses(x, y, err_e, err_c)
        sleep(0.5) #type:ignore

# === DÉMO SIMPLE ===
if __name__ == "__main__":
    try:
        print("Position (40, 40)")
        envoyer_angles_compenses(40, 40)
        sleep(2) #type:ignore
        print("Position (0, 80)")
        envoyer_angles_compenses(0, 80)
        sleep(2) #type:ignore
        print("Position (-40, 40)")
        envoyer_angles_compenses(-40, 40)
    except Exception as e:
        print("ERREUR:", e)