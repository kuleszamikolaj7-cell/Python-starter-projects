
import math
import numpy

# Funkcje obliczające objętość, masę i pole powierzchni dla różnych brył:

# Kula
def kula_objetosc(promien):
    return (4 / 3) * math.pi * promien ** 3


def kula_pole(promien):
    return 4 * math.pi * promien ** 2


def kula_masa(promien, gestosc):
    return kula_objetosc(promien) * gestosc


# Czworościan foremny
def czworoscian_objetosc(krawedz):
    return (krawedz ** 3) / (6 * math.sqrt(2))


def czworoscian_pole(krawedz):
    return math.sqrt(3) * krawedz ** 2


def czworoscian_masa(krawedz, gestosc):
    return czworoscian_objetosc(krawedz) * gestosc


# Ostrosłup prosty o podstawie prostokątnej
def ostroslup_objetosc(a, b, h):
    return (1 / 3) * a * b * h


def ostroslup_pole(a, b, h):
    return a * b + a * math.sqrt((b / 2) ** 2 + h ** 2) + b * math.sqrt((a / 2) ** 2 + h ** 2)


def ostroslup_masa(a, b, h, gestosc):
    return ostroslup_objetosc(a, b, h) * gestosc


# Stożek
def stozek_objetosc(promien, wysokosc):
    return (1 / 3) * math.pi * promien ** 2 * wysokosc


def stozek_pole(promien, wysokosc):
    return math.pi * promien * (promien + math.sqrt(promien ** 2 + wysokosc ** 2))


def stozek_masa(promien, wysokosc, gestosc):
    return stozek_objetosc(promien, wysokosc) * gestosc


# Walec
def walec_objetosc(promien, wysokosc):
    return math.pi * promien ** 2 * wysokosc


def walec_pole(promien, wysokosc):
    return 2 * math.pi * promien * (promien + wysokosc)


def walec_masa(promien, wysokosc, gestosc):
    return walec_objetosc(promien, wysokosc) * gestosc


# Elipsoida
def elipsoida_objetosc(a, b):
    return (4 / 3) * math.pi * a * b * b


def elipsoida_pole(a, b ):
    # Przybliżona formuła na pole powierzchni elipsoidy
    E= (1-(b**2/ a**2))**0.5

    return 2* math.pi*(b+a/E* numpy.arcsin(E))


def elipsoida_masa(a, b, gestosc):
    return elipsoida_objetosc(a, b) * gestosc


# Główna funkcja interakcji z użytkownikiem:
def main():
    bryly = {
        "kula": ["promień"],
        "czworościan foremny": ["krawędź"],
        "ostrosłup prosty o podstawie prostokątnej": ["długość a", "długość b", "wysokość h"],
        "stożek": ["promień", "wysokość"],
        "walec": ["promień", "wysokość"],
        "elipsoida": ["półosie a", "półosie b", "półosie c"]
    }

    operacje = {
        "objętość": 1,
        "pole powierzchni": 2,
        "masa": 3
    }

    while True:
        print("\nDostępne bryły: ")
        for bryla in bryly:
            print(f"- {bryla}")

        wybor_bryly = input("\nWybierz bryłę, dla której chcesz dokonać obliczeń: ").lower()
        if wybor_bryly not in bryly:
            print("Niepoprawny wybór bryły. Spróbuj ponownie.")
            continue

        print("\nDostępne operacje: ")
        for operacja in operacje:
            print(f"- {operacja}")

        wybor_operacji = input("\nWybierz operację (objętość, pole powierzchni, masa): ").lower()
        if wybor_operacji not in operacje:
            print("Niepoprawny wybór operacji. Spróbuj ponownie.")
            continue

        # Pobieranie parametrów od użytkownika
        parametry = []
        for parametr in bryly[wybor_bryly]:
            while True:
                try:
                    wartosc = float(input(f"Podaj {parametr} (w metrach): "))
                    if wartosc <= 0:
                        raise ValueError("Wartość musi być większa od zera.")
                    parametry.append(wartosc)
                    break
                except ValueError as e:
                    print(f"Błąd: {e}. Spróbuj ponownie.")

        # Obliczanie masy (potrzebna gęstość)
        if wybor_operacji == "masa":
            while True:
                try:
                    gestosc = float(input("Podaj gęstość materiału (w kg/m^3): "))
                    if gestosc <= 0:
                        raise ValueError("Gęstość musi być większa od zera.")
                    parametry.append(gestosc)
                    break
                except ValueError as e:
                    print(f"Błąd: {e}. Spróbuj ponownie.")

        #wynik, aby bo sie popsulo
        wynik = None

        # Wywołanie odpowiednich funkcji
        if wybor_bryly == "kula":
            promien = parametry[0]
            if wybor_operacji == "objętość":
                wynik = kula_objetosc(promien)
            elif wybor_operacji == "pole powierzchni":
                wynik = kula_pole(promien)
            elif wybor_operacji == "masa":
                gestosc = parametry[1]
                wynik = kula_masa(promien, gestosc)

        elif wybor_bryly == "czworościan foremny":
            krawedz = parametry[0]
            if wybor_operacji == "objętość":
                wynik = czworoscian_objetosc(krawedz)
            elif wybor_operacji == "pole powierzchni":
                wynik = czworoscian_pole(krawedz)
            elif wybor_operacji == "masa":
                gestosc = parametry[1]
                wynik = czworoscian_masa(krawedz, gestosc)

        elif wybor_bryly == "ostrosłup prosty o podstawie prostokątnej":
            a, b, h = parametry
            if wybor_operacji == "objętość":
                wynik = ostroslup_objetosc(a, b, h)
            elif wybor_operacji == "pole powierzchni":
                wynik = ostroslup_pole(a, b, h)
            elif wybor_operacji == "masa":
                gestosc = parametry[3]
                wynik = ostroslup_masa(a, b, h, gestosc)

        elif wybor_bryly == "stożek":
            promien, wysokosc = parametry
            if wybor_operacji == "objętość":
                wynik = stozek_objetosc(promien, wysokosc)
            elif wybor_operacji == "pole powierzchni":
                wynik = stozek_pole(promien, wysokosc)
            elif wybor_operacji == "masa":
                gestosc = parametry[2]
                wynik = stozek_masa(promien, wysokosc, gestosc)

        elif wybor_bryly == "walec":
            promien, wysokosc = parametry
            if wybor_operacji == "objętość":
                wynik = walec_objetosc(promien, wysokosc)
            elif wybor_operacji == "pole powierzchni":
                wynik = walec_pole(promien, wysokosc)
            elif wybor_operacji == "masa":
                gestosc = parametry[2]
                wynik = walec_masa(promien, wysokosc, gestosc)

        elif wybor_bryly == "elipsoida":
            a,b = parametry
            if wybor_operacji == "objętość":
                wynik = elipsoida_objetosc(a,b )
            elif wybor_operacji == "pole powierzchni":
                wynik = elipsoida_pole(a,b)
            elif wybor_operacji == "masa":
                gestosc = parametry[3]
                wynik = elipsoida_masa(a,b,gestosc)

        # Wyświetlanie wyniku
        if wynik is not None:
            print(f"\nWynik obliczenia ({wybor_operacji}) dla {wybor_bryly}: {wynik:.2f} jednostek.")
        else:
            print("Wystąpił błąd przy obliczaniu. Sprawdź wprowadzone dane.")

        # Zapytanie o kontynuację
        kontynuacja = input("\nCzy chcesz kontynuować? (tak/nie): ").lower()
        if kontynuacja != "tak":
            print("Dziękujemy za skorzystanie z programu!")
            break


main()
