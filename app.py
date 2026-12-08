from tridy_pro_pojisteni import FormularPojistence


class App:
    def __init__(self, databaze):
        self.databaze = databaze
        self.formular = FormularPojistence()

    def ukazat_menu(self):
        print("""
Zvolte akci:
1 - Přidat nového pojištěného
2 - Vypsat všechny pojištěné
3 - Vyhledat pojištěného
4 - Konec
    """)

    def spustit(self):
        print("""
    ----------------------
     EVIDENCE POJIŠTĚNÝCH
    ----------------------
        """)
        aplikaceJeAktivni = True
        while aplikaceJeAktivni:
            self.ukazat_menu()
            volba = input("Vaše volba: ")
            match volba:
                case "1":
                    self.pridat_pojistence()
                case "2":
                    self.vypsat_seznam_pojistencu()
                case "3":
                    self.vyhledat_pojistence()
                case "4":
                    print("Aplikace byla uzavřena.")
                    aplikaceJeAktivni = False
                case _:
                    print("Zadali jste neplatnou volbu. Prosím, zkuste to znovu.")

    def pridat_pojistence(self):
        pojistenec = self.formular.nacti_pojistence()

        if pojistenec is None:
            return

        self.databaze.pridat_pojistence(pojistenec)
        print(f"\nPojištěný {pojistenec.jmeno} {pojistenec.prijmeni} byl přidán do databáze!\n")
        input("Stiskněte libovolnou klávesu… ")

    def vypsat_seznam_pojistencu(self):
        print("Seznam pojistenych: \n")
        print(self.databaze.vypsat_seznam_pojistencu())
        print("")
        input("Stiskněte libovolnou klávesu… ")

    def vyhledat_pojistence(self):
        print("Vyhledani pojisteneho: \n")
        jmeno = input("Zadejte jmeno: ")
        prijmeni = input("Zadejte prijmeni: ")
        print("")
        print(self.databaze.vyhledat_pojistence(jmeno, prijmeni))
        print("")
        input("Stiskněte libovolnou klávesu… ")
