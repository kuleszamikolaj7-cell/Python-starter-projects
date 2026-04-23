import sys
import math
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QGridLayout, QPushButton, QLineEdit, QMessageBox, QApplication
from PyQt5.QtCore import Qt

class LogikaKalkulatora:
    def __init__(self):
        self.aktualna_wartosc = ""
        self.operacja = None
        self.argument = None
        self.system_liczbowy = 10

    def wprowadz_cyfre(self, cyfra):
        self.aktualna_wartosc += cyfra
        return self.pobierz_wartosc_wyswietlacza()

    def wyczysc(self):
        self.aktualna_wartosc = ""
        self.operacja = None
        self.argument = None
        return "0"

    def ustaw_operacje(self, operacja):
        if self.aktualna_wartosc:
            self.argument = self.pobierz_aktualna_wartosc()
            self.operacja = operacja
            self.aktualna_wartosc = ""

    def oblicz(self):
        if self.argument is None or not self.aktualna_wartosc:
            return "Błąd"
        try:
            wynik = 0
            aktualna = self.pobierz_aktualna_wartosc()
            if self.operacja == "+":
                wynik = self.argument + aktualna
            elif self.operacja == "-":
                wynik = self.argument - aktualna
            elif self.operacja == "*":
                wynik = self.argument * aktualna
            elif self.operacja == "/":
                if aktualna == 0:
                    raise ZeroDivisionError("Dzielenie przez zero")
                wynik = self.argument / aktualna
            elif self.operacja == "^":
                wynik = self.argument ** aktualna
            elif self.operacja == "√":
                if self.argument < 0:
                    raise ValueError("Pierwiastek z liczby ujemnej")
                wynik = math.sqrt(self.argument)
            self.argument = None
            self.operacja = None
            self.aktualna_wartosc = str(wynik)
            return self.pobierz_wartosc_wyswietlacza()
        except ZeroDivisionError as e:
            return str(e)
        except ValueError as e:
            return str(e)

    def pobierz_aktualna_wartosc(self):
        return int(self.aktualna_wartosc, self.system_liczbowy)

    def pobierz_wartosc_wyswietlacza(self):
        if self.system_liczbowy == 10:
            return self.aktualna_wartosc
        elif self.system_liczbowy == 2:
            return bin(int(self.aktualna_wartosc, 10))[2:]
        elif self.system_liczbowy == 16:
            return hex(int(self.aktualna_wartosc, 10))[2:]

    def zmien_system_liczbowy(self, system):
        self.system_liczbowy = system
        if self.aktualna_wartosc:
            self.aktualna_wartosc = str(int(self.aktualna_wartosc, self.system_liczbowy))
        return self.pobierz_wartosc_wyswietlacza()

class KalkulatorGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kalkulator")
        self.setGeometry(100, 100, 300, 400)
        self.logika = LogikaKalkulatora()
        self.inicjalizuj_ui()

    def inicjalizuj_ui(self):
        self.uklad = QVBoxLayout()
        self.wyswietlacz = QLineEdit("0")
        self.wyswietlacz.setReadOnly(True)
        self.wyswietlacz.setAlignment(Qt.AlignRight)
        self.wyswietlacz.setStyleSheet("font-size: 24px;")
        self.uklad.addWidget(self.wyswietlacz)
        self.stworz_przyciski()
        self.setLayout(self.uklad)

    def stworz_przyciski(self):
        siatka = QGridLayout()
        przyciski = {
            "0": (4, 1), "1": (3, 0), "2": (3, 1), "3": (3, 2),
            "4": (2, 0), "5": (2, 1), "6": (2, 2),
            "7": (1, 0), "8": (1, 1), "9": (1, 2),
            "+": (1, 3), "-": (2, 3), "*": (3, 3), "/": (4, 3),
            "^": (4, 2), "√": (4, 0), "C": (0, 0), "=": (0, 3),
            "Bin": (0, 1), "Hex": (0, 2)
        }
        for tekst, pozycja in przyciski.items():
            przycisk = QPushButton(tekst)
            przycisk.setStyleSheet("font-size: 18px; padding: 10px;")
            przycisk.clicked.connect(self.obsluz_klikniecie_przycisku)
            siatka.addWidget(przycisk, *pozycja)
        self.uklad.addLayout(siatka)

    def obsluz_klikniecie_przycisku(self):
        nadawca = self.sender().text()
        if nadawca.isdigit():
            self.wyswietlacz.setText(self.logika.wprowadz_cyfre(nadawca))
        elif nadawca in ["+", "-", "*", "/", "^", "√"]:
            self.logika.ustaw_operacje(nadawca)
        elif nadawca == "=":
            self.wyswietlacz.setText(self.logika.oblicz())
        elif nadawca == "C":
            self.wyswietlacz.setText(self.logika.wyczysc())
        elif nadawca == "Bin":
            self.wyswietlacz.setText(self.logika.zmien_system_liczbowy(2))
        elif nadawca == "Hex":
            self.wyswietlacz.setText(self.logika.zmien_system_liczbowy(16))
        else:
            QMessageBox.warning(self, "Błąd", "Nieobsługiwany przycisk")

def main():
    app = QApplication(sys.argv)
    kalkulator = KalkulatorGUI()
    kalkulator.show()
    sys.exit(app.exec_())

main()