class Reflector:

    REFLECTOR_WIRINGS = {
        'B': 'YRUHQSLDPXNGOKMIEBFZCWVJAT',
        'C': 'FVPJIAOYEDRZXWGCTKUQSBNMHL',
    }

    def __init__(self, name: str = 'B'):
        if name not in self.REFLECTOR_WIRINGS:
            raise ValueError(f"Réflecteur {name} inconnu")
        self.name = name
        self.wiring = self.REFLECTOR_WIRINGS[name]

    def reflect(self, char_index: int) -> int:
        return ord(self.wiring[char_index]) - ord('A')