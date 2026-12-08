from validace import ValidaceUtilities

class Pojistenec:
    def __init__(self, jmeno, prijmeni, vek, telefonni_cislo):
        self.jmeno = jmeno
        self.prijmeni = prijmeni
        self.vek = vek
        self.telefonni_cislo = telefonni_cislo

    def __str__(self):
        return str(f"{self.jmeno}\t{self.prijmeni}\t{self.vek}\t{self.telefonni_cislo}")


class DatabazePojistencu:
    def __init__(self):
        self.pojistenci = []

    def pridat_pojistence(self, pojistenec):
        self.pojistenci.append(pojistenec)

    def __str__(self):
        return f"V databázi je registrováno {len(self.pojistenci)} pojištěnců."

    def vypsat_seznam_pojistencu(self):
        vypisy = []
        for persona in self.pojistenci:
            vypisy.append(str(persona))
        if not vypisy:
            return "Žádní pojištěnci nebyli nalezeni."
        return "\n".join(sorted(vypisy))

    def vyhledat_pojistence(self, jmeno, prijmeni):
        vypisy = []
        for persona in self.pojistenci:
            if (persona.jmeno == jmeno) and (persona.prijmeni == prijmeni):
                vypisy.append(str(persona))
        if not vypisy:
            return "Žádní pojištěnci nebyli nalezeni."
        return "\n".join(sorted(vypisy))

class FormularPojistence:

    def nacti_pojistence(self):
        print("Osobní údaje pojištěného:")

        jmeno = input("Zadejte jméno: ")
        vysledek = ValidaceUtilities.validace_jmena(jmeno)
        if not vysledek.je_validny:
            print(vysledek.hlaska)
            return None

        prijmeni = input("Zadejte příjmení: ")
        vysledek = ValidaceUtilities.validace_jmena(prijmeni)
        if not vysledek.je_validny:
            print(vysledek.hlaska)
            return None

        vek = input("Zadejte věk: ")
        vysledek = ValidaceUtilities.validace_veka(vek)
        if not vysledek.je_validny:
            print(vysledek.hlaska)
            return None

        telefonni_cislo = input("Zadejte telefonní číslo v libovolném formátu: ")
        vysledek = ValidaceUtilities.validace_telefonu(telefonni_cislo)
        if not vysledek.je_validny:
            print(vysledek.hlaska)
            return None

        return Pojistenec(
            jmeno.strip(),
            prijmeni.strip(),
            vek.strip(),
            telefonni_cislo.strip()
        )