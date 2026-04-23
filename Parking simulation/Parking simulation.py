class Samochod:
    def __init__(self, numer_rejestracyjny, kolor, typ_pojazdu):
        self.numer_rejestracyjny = numer_rejestracyjny
        self.kolor = kolor
        self.typ_pojazdu = typ_pojazdu
        self.na_parkingu = False

    def wjazd_na_parking(self, parking):
        if parking.wjazd(self):
            self.na_parkingu = True

    def wyjazd_z_parkingu(self, parking):
        if parking.wyjazd(self):
            self.na_parkingu = False

    def wyswietl_informacje(self):
        print(f"Samochód: {self.numer_rejestracyjny}, Kolor: {self.kolor}, Typ: {self.typ_pojazdu}, Na parkingu: {self.na_parkingu}")


class Parking:
    OPŁATY = {'osobowy': 10, 'ciężarowy': 30, 'jednoślad': 5}

    def __init__(self):
        self.calosc_miejsc = 5
        self.zajete_miejsca = 0
        self.utarg = 0
        self.rejestracje_korzystajace = {'osobowy': [], 'ciężarowy': [], 'jednoślad': []}

    def wjazd(self, samochod):
        if self.zajete_miejsca < self.calosc_miejsc:
            self.zajete_miejsca += 1
            print(f"Samochód {samochod.numer_rejestracyjny} wjechał na parking.")
            return True
        else:
            print("Parking jest pełny!")
            return False

    def wyjazd(self, samochod):
        if self.zajete_miejsca > 0 and samochod.na_parkingu:
            self.zajete_miejsca -= 1
            oplata = self.OPŁATY[samochod.typ_pojazdu]
            self.utarg += oplata
            self.rejestracje_korzystajace[samochod.typ_pojazdu].append(samochod.numer_rejestracyjny)
            print(f"Samochód {samochod.numer_rejestracyjny} opuścił parking. Opłata: {oplata} zł.")
            return True
        else:
            print(f"Samochód {samochod.numer_rejestracyjny} nie jest na parkingu.")
            return False

    def wyswietl_liczbe_zajetych_miejsc(self):
        print(f"Zajęte miejsca: {self.zajete_miejsca}")

    def wyswietl_utarg(self):
        print(f"Bieżący utarg: {self.utarg} zł")

    def wyswietl_rejestracje_wszystkich_pojazdow(self):
        print("\nLista numerów rejestracyjnych wszystkich pojazdów, które korzystały z parkingu:")
        for typ, rejestracje in self.rejestracje_korzystajace.items():
            print(f"- {typ.capitalize()}: {rejestracje}")

    def wyswietl_rejestracje_ciezarowych(self):
        print("\nLista numerów rejestracyjnych pojazdów ciężarowych:")
        print(self.rejestracje_korzystajace['ciężarowy'])


def test_parking():
    # Tworzenie pojazdów
    samochod1 = Samochod("ABC123", "Czerwony", "osobowy")
    samochod2 = Samochod("DEF456", "Niebieski", "osobowy")
    samochod3 = Samochod("GHI789", "Zielony", "ciężarowy")
    samochod4 = Samochod("JKL012", "Żółty", "ciężarowy")
    samochod5 = Samochod("MNO345", "Czarny", "jednoślad")
    samochod6 = Samochod("PQR678", "Biały", "jednoślad")

    # Tworzenie parkingu
    parking = Parking()

    # Symulacja
    samochod1.wjazd_na_parking(parking)
    samochod2.wjazd_na_parking(parking)
    samochod3.wjazd_na_parking(parking)
    samochod2.wyjazd_z_parkingu(parking)
    parking.wyswietl_liczbe_zajetych_miejsc()
    samochod2.wjazd_na_parking(parking)
    samochod4.wjazd_na_parking(parking)
    samochod5.wjazd_na_parking(parking)
    parking.wyswietl_liczbe_zajetych_miejsc()
    parking.wyswietl_utarg()
    samochod6.wjazd_na_parking(parking)  # Parking pełny
    samochod1.wyjazd_z_parkingu(parking)
    samochod6.wjazd_na_parking(parking)
    parking.wyswietl_liczbe_zajetych_miejsc()
    parking.wyswietl_utarg()

    # Wyjazd wszystkich pojazdów
    samochod1.wyjazd_z_parkingu(parking)
    samochod2.wyjazd_z_parkingu(parking)
    samochod3.wyjazd_z_parkingu(parking)
    samochod4.wyjazd_z_parkingu(parking)
    samochod5.wyjazd_z_parkingu(parking)
    samochod6.wyjazd_z_parkingu(parking)

    # Podsumowanie
    parking.wyswietl_liczbe_zajetych_miejsc()
    parking.wyswietl_utarg()
    parking.wyswietl_rejestracje_wszystkich_pojazdow()
    parking.wyswietl_rejestracje_ciezarowych()


# Wywołanie funkcji testującej
test_parking()
