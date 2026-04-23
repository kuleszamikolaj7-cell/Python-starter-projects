import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


# Funkcja generująca gasnącą sinusoidę z szumem
def generuj_sinusoidę(A, f, gamma, t, amplituda_szum):
    # Wzór na sinusoidę z tłumieniem i szumem
    y = A * np.sin(2 * np.pi * f * t) * np.exp(-gamma * t) + ampltaituda_szum * (np.random.rand(len(t)) - 0.5)
    return t, y


def get_float_input(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                raise ValueError("Wartość nie może być ujemna.")
            return value
        except ValueError as e:
            print("Błąd:", e)


# Funkcja do bezpiecznego pobierania wartości całkowitych
def get_int_input(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                raise ValueError("Wartość musi być dodatnią liczbą całkowitą.")
            return value
        except ValueError as e:
            print("Błąd:", e)

# Pobieranie danych od użytkownika
def pobierz_parametry():
    while True:
        try:
            A = get_float_input("Podaj amplitudę A (liczba rzeczywista dla sinusoidy): ")
            f = get_float_input("Podaj częstotliwość f (liczba rzeczywista): ")
            gamma = get_float_input("Podaj współczynnik tłumienia gamma (liczba rzeczywista, większa od 0): ")
            T_max = get_float_input("Podaj maksymalny czas T_max (liczba rzeczywista): ")
            liczba_krokow = get_int_input("Podaj liczbę kroków (liczba całkowita): ")
            a = get_float_input("Podaj amplitudę szumu a (liczba rzeczywista): ")

            # Tworzenie wektora czasowego
            t = np.linspace(0, T_max, liczba_krokow)

            return A, f, gamma, t, a  # Dodano 'a' w zwracanych wartościach
        except ValueError as e:
            print(f"Błąd w pobieraniu parametrów: {e}")
            continue


# Wykres
def rysuj_wykres(t, y, A, f, gamma):
    plt.plot(t, y)
    plt.title(f"Gasnąca Sinusoida (A={A}, f={f}, gamma={gamma})")
    plt.xlabel("Czas (t)")
    plt.ylabel("Amplituda (y)")
    plt.grid(True)
    plt.show()


# Zapis do pliku
def zapisz_do_pliku(t, y):
    save = input("Czy chcesz zapisać dane do pliku? (tak/nie): ").strip().lower()
    if save == 'tak':
        plik = input("Podaj nazwę pliku (bez rozszerzenia): ").strip() + ".csv"
        data = pd.DataFrame({"t": t, "y": y})
        data.to_csv(plik, index=False, sep="\t")
        print(f"Dane zapisano do pliku {plik}.")


# Główna część programu
def main():
    # Pobierz parametry od użytkownika
    A, f, gamma, t, a = pobierz_parametry()

    # Generowanie gasnącej sinusoida
    amplituda_szum = a  # Amplituda szumu (przekazujemy wartość a)
    t, y = generuj_sinusoidę(A, f, gamma, t, amplituda_szum)

    # Rysowanie wykresu
    rysuj_wykres(t, y, A, f, gamma)

    # Zapytanie, czy zapisać dane do pliku
    zapisz = input("Czy chcesz zapisać dane do pliku? (tak/nie): ").strip().lower()
    if zapisz == 'tak':
        plik = input("Podaj nazwę pliku (bez rozszerzenia): ").strip() + ".csv"
        data = pd.DataFrame({"t": t, "y": y})
        data.to_csv(plik, index=False, sep="\t")
        print(f"Dane zapisano do pliku {plik}.")

main()
