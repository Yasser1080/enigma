# Machine Enigma M3

Simulation historiquement fidèle de la machine de chiffrement Enigma M3 utilisée par l'armée allemande (Wehrmacht) pendant la Seconde Guerre mondiale. Implémentation en Python avec interface CLI interactive.

## Description

Ce projet reproduit le fonctionnement complet de la machine Enigma M3 :
- Câblages authentiques des rotors historiques
- Mécanisme de double-stepping (particularité mécanique de l'Enigma)
- Plugboard (tableau de connexions)
- Réflecteur garantissant la propriété de réciproque (chiffrer = déchiffrer)

## Fonctionnalités

- 5 rotors historiques (I, II, III, IV, V)
- 2 réflecteurs (B et C)
- Plugboard configurable (maximum 10 paires de lettres)
- Ring settings (réglage des bagues)
- Double-stepping du rotor central (comportement historique)
- Interface CLI intuitive avec menu interactif
- Chiffrement = Déchiffrement (même opération grâce au réflecteur)

## Prérequis

- Python 3.6 ou supérieur

Vérifier votre version Python :
```bash
python3 --version
```

## Installation et Lancement

```bash
# Cloner le projet
git clone https://github.com/Yasser1080/enigma
cd enigma

# Lancer l'interface interactive
python3 main.py
```

## Utilisation

### Configuration par défaut

Au lancement, une configuration par défaut est déjà chargée :
- Rotors : I, II, III
- Positions : AAA
- Ring settings : 1, 1, 1
- Réflecteur : B
- Plugboard : aucun

Vous pouvez utiliser directement cette configuration ou la personnaliser via le menu.

### Menu interactif

```
1. Configurer la machine    - Choisir rotors, positions, plugboard...
2. Chiffrer / Déchiffrer     - Traiter un message
3. Réinitialiser positions   - Remettre les rotors à leur état initial
4. Afficher configuration    - Voir la configuration actuelle
5. Quitter                   - Sortir du programme
```

Note : Dans le menu de configuration, appuyez simplement sur Entrée pour conserver les valeurs par défaut proposées entre crochets.

### Fonctionnement

**Chiffrement :**
- Saisir votre message
- La machine chiffre et affiche le résultat
- Les positions des rotors changent après chaque lettre

**Déchiffrement :**

IMPORTANT : Vous devez réinitialiser les positions aux valeurs exactes utilisées pour le chiffrement.

1. Utiliser l'option "3. Réinitialiser positions"
2. Restaurer les positions initiales du chiffrement
3. Saisir le message chiffré
4. Récupérer le message original

**Exemple :**
```
1. Chiffrer "HELLO" avec positions AAA
   Résultat : "ILBDA" (positions deviennent AAF)

2. Réinitialiser à AAA

3. Déchiffrer "ILBDA"
   Résultat : "HELLO"
```

## Structure du projet

- core → logique de base : rotor, reflector, plugboard.
- core.enigma → moteur de la machine : chiffrement/déchiffrement + rotation des rotors.
- core.config → configuration : rotors/réflecteurs disponibles + validation + build_enigma (factory).
- main.py → interface console interactive : saisie des paramètres, affichage config, exécution.

![Structure du projet Enigma](Structure%20Enigma.png)

## Auteur

Yasser IBOUDA
Master 2 MIAGE
Université Paris Cité