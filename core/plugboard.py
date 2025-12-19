class Plugboard:

    def __init__(self, pairs: str = ''):
        self.mapping = {}
        self._setup_pairs(pairs)

    def _setup_pairs(self, pairs: str):
        if not pairs:
            return

        pairs = pairs.replace(' ', '').replace('/', '').replace('-', '').upper()

        if len(pairs) % 2 != 0:
            raise ValueError("Le nombre de lettres doit être pair")

        used_letters = set()
        for i in range(0, len(pairs), 2):
            letter1, letter2 = pairs[i], pairs[i + 1]

            if letter1 == letter2:
                raise ValueError(f"Une lettre ne peut pas être connectée à elle-même : {letter1}")
            if letter1 in used_letters or letter2 in used_letters:
                raise ValueError(f"Lettre déjà utilisée : {letter1} ou {letter2}")
            if not (letter1.isalpha() and letter2.isalpha()):
                raise ValueError(f"Lettres invalides : {letter1}, {letter2}")

            self.mapping[letter1] = letter2
            self.mapping[letter2] = letter1
            used_letters.add(letter1)
            used_letters.add(letter2)

        if len(used_letters) > 20:
            raise ValueError("Maximum 10 paires (20 lettres)")

    def swap(self, char: str) -> str:
        return self.mapping.get(char, char)

    def get_pairs(self) -> list:
        pairs = []
        seen = set()
        for letter1, letter2 in self.mapping.items():
            if letter1 not in seen:
                pairs.append((letter1, letter2))
                seen.add(letter1)
                seen.add(letter2)
        return sorted(pairs)