#Ce code a été élaboré avec l'assistance de Grok, une intelligence artificielle développée par xAI

# Date de génération : 10 novembre 2025
# Outil : Grok (xAI) – https://grok.x.ai

# calibration_angles.py
from machine import Pin, PWM
from time import sleep

# --- Fonction corrigée ---
def angle_to_duty(angle_deg):
    pulse_width_us = 500 + (2000 * angle_deg / 180)
    return int((pulse_width_us / 20000) * 65535)

# Configuration servos
servo_epaule = PWM(Pin(0))
servo_coude = PWM(Pin(1))
servo_epaule.freq(50)
servo_coude.freq(50)

def set_servo(servo, angle):
    servo.duty_u16(angle_to_duty(angle))

print("=== CALIBRATION SERVOS - BANC X ===")
angles = list(range(0, 181, 10))

# === Calibration ÉPAULE ===
print("\nCalibration servo ÉPAULE (GP0)")
for angle in angles:
    set_servo(servo_epaule, angle)
    input(f"  → {angle}° envoyé. Mesurez l'angle réel → ENTER")

# === Calibration COUDE ===
print("\nCalibration servo COUDE (GP1)")
for angle in angles:
    set_servo(servo_coude, angle)
    input(f"  → {angle}° envoyé. Mesurez l'angle réel → ENTER")

print("\nCalibration terminée ! Remplissez calibration_données_X.txt")