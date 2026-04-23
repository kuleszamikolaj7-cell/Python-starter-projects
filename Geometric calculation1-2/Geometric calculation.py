import math

class Solid:
    def __init__(self, name, rho):
        self.name = name  # Nazwa bryły
        self.rho = rho    # Gęstość

    def raport(self):
        print(f"\nBryła: {self.name}")
        print(f"Gęstość (rho): {self.rho} kg/m^3")
        print(f"Objętość: {self.objetosc():.2f} m^3")
        print(f"Pole powierzchni: {self.pole():.2f} m^2")
        print(f"Masa: {self.masa():.2f} kg")

    def masa(self):
        return self.objetosc() * self.rho


class Kula(Solid):
    def __init__(self, promien, rho):
        super().__init__("Kula", rho)
        self.promien = promien

    def objetosc(self):
        return (4 / 3) * math.pi * self.promien ** 3

    def pole(self):
        return 4 * math.pi * self.promien ** 2


class Czworoscian(Solid):
    def __init__(self, krawedz, rho):
        super().__init__("Czworościan foremny", rho)
        self.krawedz = krawedz

    def objetosc(self):
        return (self.krawedz ** 3) / (6 * math.sqrt(2))

    def pole(self):
        return math.sqrt(3) * self.krawedz ** 2


class OstroslupProstokatny(Solid):
    def __init__(self, a, b, h, rho):
        super().__init__("Ostrosłup prostokątny", rho)
        self.a = a
        self.b = b
        self.h = h

    def objetosc(self):
        return (1 / 3) * self.a * self.b * self.h

    def pole(self):
        return (self.a * self.b + self.a * math.sqrt((self.b / 2) ** 2 + self.h ** 2) +
                self.b * math.sqrt((self.a / 2) ** 2 + self.h ** 2))


class Stozek(Solid):
    def __init__(self, promien, wysokosc, rho):
        super().__init__("Stożek", rho)
        self.promien = promien
        self.wysokosc = wysokosc

    def objetosc(self):
        return (1 / 3) * math.pi * self.promien ** 2 * self.wysokosc

    def pole(self):
        return math.pi * self.promien * (self.promien + math.sqrt(self.promien ** 2 + self.wysokosc ** 2))


class Walec(Solid):
    def __init__(self, promien, wysokosc, rho):
        super().__init__("Walec", rho)
        self.promien = promien
        self.wysokosc = wysokosc

    def objetosc(self):
        return math.pi * self.promien ** 2 * self.wysokosc

    def pole(self):
        return 2 * math.pi * self.promien * (self.promien + self.wysokosc)


class Elipsoida(Solid):
    def __init__(self, a, b, rho):
        super().__init__("Elipsoida", rho)
        self.a = a
        self.b = b

    def objetosc(self):
        return (4 / 3) * math.pi * self.a * self.b ** 2

    def pole(self):
        # Przybliżenie pola elipsoidy obrotowej
        e = math.sqrt(1 - (self.b ** 2 / self.a ** 2))
        return 2 * math.pi * (self.b + (self.a / e) * math.asin(e))


# Tworzenie obiektów dla każdej z brył z wybranymi parametrami i gęstością
bryly = [
    Kula(promien=3, rho=500),
    Czworoscian(krawedz=2, rho=800),
    OstroslupProstokatny(a=4, b=3, h=6, rho=1000),
    Stozek(promien=2, wysokosc=5, rho=1200),
    Walec(promien=3, wysokosc=7, rho=700),
    Elipsoida(a=5, b=3, rho=900)
]

# Wywołanie metody raport() dla każdej bryły w liście
for bryla in bryly:
    bryla.raport()
