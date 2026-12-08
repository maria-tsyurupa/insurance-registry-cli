import re

class VysledekValidace:
    def __init__(self, je_validny, hlaska=""):
        self.je_validny = je_validny
        self.hlaska = hlaska

class ValidaceUtilities:

    def neni_prazdne(hodnota, nazev_pole):
        if not hodnota.strip():
            return VysledekValidace(False, f"{nazev_pole} nesmí být prázdné pole.")
        return VysledekValidace(True)

    def validace_jmena(jmeno):
        jmeno = jmeno.strip()

        validace_prazdneho_pole = ValidaceUtilities.neni_prazdne(jmeno, "Jméno a příjmení")
        if not validace_prazdneho_pole.je_validny:
            return validace_prazdneho_pole

        pattern = r"^[A-Za-zÀ-ž -]+$"

        if not re.match(pattern, jmeno):
            return VysledekValidace(
                False,
                "Jméno a příjmení může obsahovat pouze písmena, mezery nebo pomlčku."
            )

        return VysledekValidace(True)

    def validace_veka(vek):
        vek = vek.strip()

        validace_prazdneho_pole = ValidaceUtilities.neni_prazdne(vek, "Věk")
        if not validace_prazdneho_pole.je_validny:
            return validace_prazdneho_pole

        if not vek.isdigit():
            return VysledekValidace(False, "Věk musí být číslo.")

        vek_int = int(vek)

        if vek_int < 0 or vek_int > 150:
            return VysledekValidace(False, "Věk musí být v rozmezí 0–150.")

        return VysledekValidace(True)

    def validace_telefonu(telefonni_cislo):
        telefonni_cislo = telefonni_cislo.strip()

        validace_prazdneho_pole = ValidaceUtilities.neni_prazdne(telefonni_cislo, "Telefonní číslo")
        if not validace_prazdneho_pole.je_validny:
            return validace_prazdneho_pole

        return VysledekValidace(True)
