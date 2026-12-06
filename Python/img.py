import time

print("="*70)
print("   Bienvenue sur le calculateur d'IMG (Indice de Masse Grasse)")
print("="*70)

time.sleep(1)

imc = float(input("Votre IMC (Indice de Masse Corporelle) : "))
poids = float(input("Votre poids (kg) : "))
taille = float(input("Votre taille (cm) : "))
age = int(input("Votre âge : "))

img = (1.2 * imc) + (0.23 * age) - 10.8 - 5.4

time.sleep(1)

print("Calcul en cours...")

time.sleep(1)

print("Votre IMG est de", round(img, 2))

time.sleep(1)   
if 5 <= img < 10:
	print("Vous êtes écorché 😱")
elif 10 <= img < 15:
    print("Vous êtes athlétique 😎")
elif 15 <= img < 20:
    print("Vous êtes en forme 🙂")
elif 20 <= img < 25:
    print("Vous êtes dans la moyenne 😐")
elif img >= 25:
    print("Vous êtes en surpoids 😨")
    