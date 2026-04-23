import math
def main():
     while True:
         kwota_kredytu = float(input(f"podaj kwotę kredytu(zł):"))
         oprocentowanie = float(input("podaj oprocentowanie(%):"))/100
         ilosc_lat = float(input("podaj ilość lat:"))
         dochod = float(input("podaj swój miesięczny dochód"))

         liczba_rat = ilosc_lat * 12
         miesieczna_stopa = oprocentowanie/12
         maksymalna_rata = dochod / 3
         #R = {N *(r / k) * [1+(r / k)]^n} / {[1+(r / k)]^n – 1}
         miesieczna_rata =kwota_kredytu * (miesieczna_stopa * (1 + miesieczna_stopa) ** liczba_rat) / ((1 + miesieczna_stopa) ** liczba_rat - 1)
         if miesieczna_rata <= maksymalna_rata :
             print(f"Kredyt jest dostępny. Miesięczna rata wynosi:{miesieczna_rata:.2f} zł")
             powtorz = input("Czy chcesz wykonać kolejne obliczenia? (tak/nie): ")
             if powtorz.lower() != "tak":
                 break
         else:
            print(f"Kredyt nie jest dostępny. Miesięczna rat przekracza 1/3 dochodu")

            powtorz = input("Czy chcesz wykonać kolejne obliczenia? (tak/nie): ")
            if powtorz.lower() != "tak":
                break
main()

