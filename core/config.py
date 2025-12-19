from dataclasses import dataclass


@dataclass
class EnigmaConfig:
    rotors: tuple
    rotor_positions: str
    ring_settings: tuple
    reflector: str
    plugboard_pairs: str


class ConfigValidator:

    VALID_ROTORS = {'I', 'II', 'III', 'IV', 'V'}
    VALID_REFLECTORS = {'B', 'C'}

    @staticmethod
    def validate_rotors(rotors: tuple) -> tuple:
        if len(rotors) != 3:
            raise ValueError("3 rotors nécessaires")
        if len(set(rotors)) != 3:
            raise ValueError("Les rotors doivent être différents")
        invalid = [r for r in rotors if r not in ConfigValidator.VALID_ROTORS]
        if invalid:
            raise ValueError(f"Rotors invalides : {', '.join(invalid)}")
        return rotors

    @staticmethod
    def validate_positions(positions: str) -> str:
        positions = positions.upper()
        if len(positions) != 3:
            raise ValueError("3 positions nécessaires")
        if not all(c.isalpha() and 'A' <= c <= 'Z' for c in positions):
            raise ValueError("Positions invalides (A-Z uniquement)")
        return positions

    @staticmethod
    def validate_rings(rings: tuple) -> tuple:
        if len(rings) != 3:
            raise ValueError("3 ring settings nécessaires")
        if not all(isinstance(r, int) and 1 <= r <= 26 for r in rings):
            raise ValueError("Ring settings doivent être entre 1 et 26")
        return rings

    @staticmethod
    def validate_reflector(reflector: str) -> str:
        reflector = reflector.upper()
        if reflector not in ConfigValidator.VALID_REFLECTORS:
            raise ValueError(f"Réflecteur invalide. Utilisez : {', '.join(ConfigValidator.VALID_REFLECTORS)}")
        return reflector

    @staticmethod
    def validate_plugboard(plugboard: str) -> str:
        if not plugboard:
            return ''

        invalid_chars = [c for c in plugboard if not (c.isalpha() or c in ' -')]
        if invalid_chars:
            raise ValueError(f"Caractères invalides dans le plugboard : {', '.join(set(invalid_chars))}. Utilisez uniquement des lettres")

        plugboard = plugboard.replace(' ', '').replace('-', '').upper()

        non_alpha = [c for c in plugboard if not ('A' <= c <= 'Z')]
        if non_alpha:
            raise ValueError(f"Caractères non-alphabétiques : {', '.join(set(non_alpha))}")

        if len(plugboard) % 2 != 0:
            raise ValueError(f"Le plugboard doit contenir un nombre pair de lettres (vous avez {len(plugboard)} lettres)")

        if len(plugboard) > 20:
            raise ValueError(f"Maximum 10 paires (20 lettres). Vous avez {len(plugboard)//2} paires ({len(plugboard)} lettres)")

        used = set()
        for i in range(0, len(plugboard), 2):
            a, b = plugboard[i], plugboard[i+1]
            if a == b:
                raise ValueError(f"Une lettre ne peut être connectée à elle-même : {a}{a}")
            if a in used:
                raise ValueError(f"Lettre déjà utilisée dans une autre paire : {a}")
            if b in used:
                raise ValueError(f"Lettre déjà utilisée dans une autre paire : {b}")
            used.add(a)
            used.add(b)

        return plugboard

    @classmethod
    def parse_and_validate(
        cls,
        rotors: tuple,
        positions: str,
        rings: tuple,
        reflector: str,
        plugboard: str
    ) -> EnigmaConfig:
        return EnigmaConfig(
            rotors=cls.validate_rotors(rotors),
            rotor_positions=cls.validate_positions(positions),
            ring_settings=cls.validate_rings(rings),
            reflector=cls.validate_reflector(reflector),
            plugboard_pairs=cls.validate_plugboard(plugboard)
        )


def build_enigma(config: EnigmaConfig):
    from .enigma import Enigma
    return Enigma(
        rotors=config.rotors,
        rotor_positions=config.rotor_positions,
        ring_settings=config.ring_settings,
        reflector=config.reflector,
        plugboard_pairs=config.plugboard_pairs
    )