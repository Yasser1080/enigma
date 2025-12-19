class Rotor:

    ROTOR_SPECS = {
        'I':    ('EKMFLGDQVZNTOWYHXUSPAIBRCJ', 'Q'),
        'II':   ('AJDKSIRUXBLHWTMCQGZNPYFVOE', 'E'),
        'III':  ('BDFHJLCPRTXVZNYEIWGAKMUSQO', 'V'),
        'IV':   ('ESOVPZJAYQUIRHXLNFTGKDCMWB', 'J'),
        'V':    ('VZBRGITYUPSDNHLXAWMJQOFECK', 'Z'),
    }

    def __init__(self, name: str, position: str = 'A', ring_setting: int = 1):
        if name not in self.ROTOR_SPECS:
            raise ValueError(f"Rotor {name} inconnu")
        self.name = name
        self.wiring, self.notch = self.ROTOR_SPECS[name]
        self.position = ord(position) - ord('A')
        self.ring_setting = ring_setting - 1

    def set_position(self, position: str) -> None:
        self.position = ord(position) - ord('A')

    def get_position(self) -> str:
        return chr(self.position + ord('A'))

    def step(self) -> None:
        self.position = (self.position + 1) % 26

    def is_at_notch(self) -> bool:
        return self.get_position() in self.notch

    def forward(self, char_index: int) -> int:
        shift = self.position - self.ring_setting
        char_index = (char_index + shift) % 26
        char_index = ord(self.wiring[char_index]) - ord('A')
        return (char_index - shift) % 26

    def backward(self, char_index: int) -> int:
        shift = self.position - self.ring_setting
        char_index = (char_index + shift) % 26
        char = chr(char_index + ord('A'))
        char_index = self.wiring.index(char)
        return (char_index - shift) % 26