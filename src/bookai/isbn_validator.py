class ISBNValidator:
    @staticmethod
    def _normaliser(isbn: str) -> str:
        return isbn.replace("-", "").replace(" ", "").upper()

    @staticmethod
    def isbn13_est_valide(isbn: str) -> bool:
        chiffres = ISBNValidator._normaliser(isbn)

        if len(chiffres) != 13 or not chiffres.isdigit():
            return False

        total = sum(
            int(chiffre) * (1 if index % 2 == 0 else 3)
            for index, chiffre in enumerate(chiffres)
        )
        return total % 10 == 0

    @staticmethod
    def isbn10_est_valide(isbn: str) -> bool:
        chiffres = ISBNValidator._normaliser(isbn)

        if len(chiffres) != 10:
            return False
        if not chiffres[:9].isdigit():
            return False
        if chiffres[-1] not in "0123456789X":
            return False

        total = sum(
            int(chiffre) * (10 - index)
            for index, chiffre in enumerate(chiffres[:9])
        )
        cle = 10 if chiffres[-1] == "X" else int(chiffres[-1])

        return (total + cle) % 11 == 0