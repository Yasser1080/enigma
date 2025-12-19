#!/usr/bin/env python3
from core import Enigma, ConfigValidator, build_enigma


class EnigmaInterface:

    def __init__(self):
        self.enigma = Enigma()
        self.initial_config = None
        self.save_initial_state()

    def save_initial_state(self):
        self.initial_config = {
            'rotors': ('I', 'II', 'III'),
            'positions': self.enigma.get_rotor_positions(),
            'rings': (1, 1, 1),
            'reflector': 'B',
            'plugboard': ''
        }

    def display_header(self):
        print("\n" + "=" * 70)
        print(" " * 22 + "MACHINE ENIGMA M3")
        print("=" * 70)

    def display_menu(self):
        print("\n" + "-" * 70)
        print("MENU PRINCIPAL")
        print("-" * 70)
        print(f"Positions: {self.enigma.get_rotor_positions()}")
        print()
        print("1. Configurer la machine")
        print("2. Chiffrer / Déchiffrer un message")
        print("3. Réinitialiser les positions")
        print("4. Afficher la configuration")
        print("5. Quitter")
        print("-" * 70)

    def configure_machine(self):
        print("\n" + "=" * 70)
        print("CONFIGURATION DE LA MACHINE")
        print("=" * 70)
        print()

        print("Rotors disponibles: I, II, III, IV, V")
        rotors_input = input("Rotors (ex: I II III) [I II III]: ").strip()
        if rotors_input:
            if not all(part.replace('I', '').replace('V', '') == '' or part in ['I', 'II', 'III', 'IV', 'V'] for part in rotors_input.split()):
                print("Erreur: Utilisez uniquement les rotors I, II, III, IV, V")
                return
            rotors = tuple(rotors_input.split())
        else:
            rotors = ('I', 'II', 'III')

        positions_input = input("Positions (ex: AAA) [AAA]: ").strip().upper()
        if positions_input:
            if not positions_input.isalpha():
                print("Erreur: Les positions doivent contenir uniquement des lettres")
                return
            if not all('A' <= c <= 'Z' for c in positions_input):
                print("Erreur: Les positions doivent être des lettres de A à Z")
                return
            positions = positions_input
        else:
            positions = 'AAA'

        rings_input = input("Ring settings (ex: 1 1 1) [1 1 1]: ").strip()
        if rings_input:
            try:
                rings = tuple(map(int, rings_input.split()))
                if any(r < 1 or r > 26 for r in rings):
                    print("Erreur: Ring settings doivent être entre 1 et 26")
                    return
            except ValueError:
                print("Erreur: Ring settings doivent être des nombres entiers")
                return
        else:
            rings = (1, 1, 1)

        reflector_input = input("Réflecteur (B ou C) [B]: ").strip().upper()
        if reflector_input:
            if reflector_input not in ['B', 'C']:
                print("Erreur: Le réflecteur doit être B ou C")
                return
            reflector = reflector_input
        else:
            reflector = 'B'

        plugboard_input = input("Plugboard (ex: AB CD EF) []: ").strip().upper()
        if plugboard_input:
            cleaned = plugboard_input.replace(' ', '').replace('-', '')
            if not cleaned.isalpha():
                print("Erreur: Le plugboard doit contenir uniquement des lettres et espaces")
                return
            if not all('A' <= c <= 'Z' for c in cleaned):
                print("Erreur: Le plugboard doit contenir uniquement des lettres de A à Z")
                return
            plugboard = plugboard_input
        else:
            plugboard = ''

        # Validation and build
        try:
            config = ConfigValidator.parse_and_validate(
                rotors=rotors,
                positions=positions,
                rings=rings,
                reflector=reflector,
                plugboard=plugboard
            )
            self.enigma = build_enigma(config)
            self.initial_config = {
                'rotors': config.rotors,
                'positions': config.rotor_positions,
                'rings': config.ring_settings,
                'reflector': config.reflector,
                'plugboard': config.plugboard_pairs
            }
            print("\n✓ Machine configurée avec succès !")
            self.display_config()
        except ValueError as e:
            print(f"\nErreur de configuration: {e}")
        except Exception as e:
            print(f"\nErreur inattendue: {e}")

    def process_message(self):
        print("\n" + "=" * 70)
        print("CHIFFRER / DÉCHIFFRER")
        print("=" * 70)
        print(f"Positions actuelles: {self.enigma.get_rotor_positions()}")
        print(f"Positions initiales: {self.initial_config['positions']}")
        print()
        message = input("Message: ").strip()
        if not message:
            print("Message vide")
            return
        result = self.enigma.encrypt(message)
        print(f"\n✓ Résultat: {result}")
        print(f"Positions après: {self.enigma.get_rotor_positions()}")
        print()
        print("Pour déchiffrer, réinitialisez d'abord les positions (option 3)")

    def reset_positions(self):
        print("\n" + "=" * 70)
        print("RÉINITIALISER LES POSITIONS")
        print("=" * 70)
        print(f"Positions actuelles: {self.enigma.get_rotor_positions()}")
        print(f"Positions initiales: {self.initial_config['positions']}")
        print()
        choice = input("Restaurer aux positions initiales? (o/n) [o]: ").strip().lower()
        if choice != 'n':
            self.enigma.set_rotor_positions(self.initial_config['positions'])
            print(f"\n✓ Positions restaurées à: {self.enigma.get_rotor_positions()}")
        else:
            positions = input("Entrez les positions (ex: AAA): ").strip().upper()
            if len(positions) == 3:
                self.enigma.set_rotor_positions(positions)
                print(f"\n✓ Positions définies à: {self.enigma.get_rotor_positions()}")
            else:
                print("Erreur: 3 positions nécessaires")

    def display_config(self):
        print("\n" + "=" * 70)
        print("CONFIGURATION ACTUELLE")
        print("=" * 70)
        print(f"Rotors: {self.initial_config['rotors']}")
        print(f"Positions actuelles: {self.enigma.get_rotor_positions()}")
        print(f"Positions initiales: {self.initial_config['positions']}")
        print(f"Ring settings: {self.initial_config['rings']}")
        print(f"Réflecteur: {self.initial_config['reflector']}")
        print(f"Plugboard: {self.initial_config['plugboard'] if self.initial_config['plugboard'] else 'Aucun'}")
        print("=" * 70)

    def run(self):
        self.display_header()
        print("\nBienvenue! Une configuration par défaut est déjà chargée.")
        while True:
            self.display_menu()
            choice = input("\nChoix: ").strip()
            if choice == '1':
                self.configure_machine()
            elif choice == '2':
                self.process_message()
            elif choice == '3':
                self.reset_positions()
            elif choice == '4':
                self.display_config()
            elif choice == '5':
                print("\nAu revoir !")
                break
            else:
                print("\nChoix invalide. Choisissez 1, 2, 3, 4 ou 5.")

def main():
    try:
        interface = EnigmaInterface()
        interface.run()
    except KeyboardInterrupt:
        print("\n\nInterruption détectée. Au revoir !")
    except Exception as e:
        print(f"\nErreur fatale: {e}")


if __name__ == '__main__':
    main()