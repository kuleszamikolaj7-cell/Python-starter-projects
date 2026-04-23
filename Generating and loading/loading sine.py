import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy.optimize import curve_fit


# Funkcja gasnącej sinusoidy
def wygasająca(t, A, f, gamma):
    return A * np.sin(2 * np.pi * f * t) * np.exp(-gamma * t)


# Funkcja do wczytywania danych z pliku
def załaduj():
    while True:
        try:
            filename = input("Podaj nazwę pliku z danymi (z rozszerzeniem .csv): ").strip()
            data = pd.read_csv(filename, sep="\t")
            t = np.array(data['t'])
            y = np.array(data['y'])
            return t, y
        except Exception as e:
            print(f"Błąd podczas wczytywania pliku: {e}. Spróbuj ponownie.")


# Dopasowanie parametrów A, f, gamma do danych
def dopasuj(t, y):
    # Początkowe wartości dla A, f, gamma
    inicjalizacja = [1.0, 1.0, 0.1]
    try:
        # Dopasowanie funkcji gasnącej sinusoidy do danych
        popt, _ = curve_fit(wygasająca, t, y, p0=inicjalizacja)
        A_fit, f_fit, gamma_fit = popt
        return A_fit, f_fit, gamma_fit
    except Exception as e:
        print(f"Błąd podczas dopasowywania parametrów: {e}")
        return None, None, None


# Główna funkcja programu
def main():
    # Wczytanie danych z pliku
    t, y = załaduj()

    # Wyświetlenie danych na wykresie
    plt.scatter(t, y, label="Oryginalne dane")
    plt.xlabel("Czas (t)")
    plt.ylabel("Amplituda (y)")
    plt.title("Gasnąca sinusoida z szumem (wczytane dane)")
    plt.grid()

    # Zapytanie, czy użytkownik chce dopasować parametry
    czy_dopasować = input("Czy chcesz dopasować parametry A, f, gamma? (tak/nie): ").strip().lower()

    if czy_dopasować == 'tak':
        # Dopasowanie parametrów A, f, gamma
        A_fit, f_fit, gamma_fit = dopasuj(t, y)

        if A_fit is not None:
            print(f"Dopasowane parametry: A = {A_fit:.2f}, f = {f_fit:.2f}, gamma = {gamma_fit:.2f}")

            # Wygenerowanie dopasowanej funkcji
            y_fit = wygasająca(t, A_fit, f_fit, gamma_fit)

            # Rysowanie dopasowanego przebiegu na wykresie
            plt.plot(t, y_fit, label="Dopasowany przebieg", color='red', linestyle='--')
            # Wyświetlenie wykresu
            plt.legend()

    # Wyświetlenie wykresu przed zapisaniem
    plt.show()

    # Pytanie, czy użytkownik chce zapisać wykres
    save2 = input("Czy chcesz zapisać wykres? (tak/nie): ").strip().lower()
    if save2 == 'tak':
        plik2 = input("Podaj nazwę pliku (bez rozszerzenia): ").strip() + ".png"
        # Zapisanie wykresu
        plt.savefig(plik2)
        print(f"Wykres zapisano do pliku {plik2}.")

        # Zamknięcie bieżącego wykresu, aby uniknąć nadpisania
        plt.close()

        # Ponowne załadowanie obrazu i jego wyświetlenie
        img = plt.imread(plik2)
        plt.imshow(img)
        plt.axis('off')  # Ukrywa osie na obrazie
        plt.show()

main()
