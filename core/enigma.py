from .rotor import Rotor
from .reflector import Reflector
from .plugboard import Plugboard


class Enigma:

    def __init__(
        self,
        rotors: tuple = ('I', 'II', 'III'),
        rotor_positions: str = 'AAA',
        ring_settings: tuple = (1, 1, 1),
        reflector: str = 'B',
        plugboard_pairs: str = ''
    ):
        self._validate_configuration(rotors, rotor_positions, ring_settings)

        self.left_rotor = Rotor(rotors[0], rotor_positions[0], ring_settings[0])
        self.middle_rotor = Rotor(rotors[1], rotor_positions[1], ring_settings[1])
        self.right_rotor = Rotor(rotors[2], rotor_positions[2], ring_settings[2])
        self.reflector = Reflector(reflector)
        self.plugboard = Plugboard(plugboard_pairs)

        self._initial_positions = rotor_positions

    def _validate_configuration(self, rotors: tuple, positions: str, rings: tuple) -> None:
        if len(rotors) != 3 or len(positions) != 3 or len(rings) != 3:
            raise ValueError("Configuration invalide : 3 rotors, positions et ring settings nécessaires")

    # Double stepping mechanism
    def _step_rotors(self) -> None:
        if self.middle_rotor.is_at_notch():
            self.middle_rotor.step()
            self.left_rotor.step()
        elif self.right_rotor.is_at_notch():
            self.middle_rotor.step()
        self.right_rotor.step()

    def encrypt_char(self, char: str) -> str:
        char = char.upper()
        if not char.isalpha():
            return char

        self._step_rotors()
        char = self.plugboard.swap(char)
        char_index = ord(char) - ord('A')

        # Forward: right → left → reflector
        char_index = self.right_rotor.forward(char_index)
        char_index = self.middle_rotor.forward(char_index)
        char_index = self.left_rotor.forward(char_index)
        char_index = self.reflector.reflect(char_index)

        # Backward: reflector → left → right
        char_index = self.left_rotor.backward(char_index)
        char_index = self.middle_rotor.backward(char_index)
        char_index = self.right_rotor.backward(char_index)

        char = chr(char_index + ord('A'))
        return self.plugboard.swap(char)

    def encrypt(self, message: str) -> str:
        return ''.join(self.encrypt_char(char) for char in message)

    def decrypt(self, message: str) -> str:
        return self.encrypt(message)

    def reset(self) -> None:
        self.left_rotor.set_position(self._initial_positions[0])
        self.middle_rotor.set_position(self._initial_positions[1])
        self.right_rotor.set_position(self._initial_positions[2])

    def get_rotor_positions(self) -> str:
        return (
            self.left_rotor.get_position() +
            self.middle_rotor.get_position() +
            self.right_rotor.get_position()
        )

    def set_rotor_positions(self, positions: str) -> None:
        if len(positions) != 3:
            raise ValueError("3 positions nécessaires")
        self.left_rotor.set_position(positions[0])
        self.middle_rotor.set_position(positions[1])
        self.right_rotor.set_position(positions[2])

    def get_configuration(self) -> dict:
        return {
            'rotors': (self.left_rotor.name, self.middle_rotor.name, self.right_rotor.name),
            'positions': self.get_rotor_positions(),
            'ring_settings': (
                self.left_rotor.ring_setting + 1,
                self.middle_rotor.ring_setting + 1,
                self.right_rotor.ring_setting + 1
            ),
            'reflector': self.reflector.name,
            'plugboard': ' '.join(f"{a}{b}" for a, b in self.plugboard.get_pairs())
        }

    def __repr__(self):
        config = self.get_configuration()
        return (
            f"EnigmaM3(\n"
            f"  Rotors: {config['rotors']}\n"
            f"  Positions: {config['positions']}\n"
            f"  Ring Settings: {config['ring_settings']}\n"
            f"  Reflector: {config['reflector']}\n"
            f"  Plugboard: {config['plugboard'] or 'aucun'}\n"
            f")"
        )