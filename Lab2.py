import statistics
import matplotlib.pyplot as plt  

while True:
    UserInput = input("\n--- NOWE OBLICZENIA ---\nWprowadź ciąg liczb całkowitych oddzielonych spacją: ")
    UserList = []
    
    if UserInput:
        UserList = [
            int(x) for x in UserInput.split() 
            if x.isdigit() or (x.startswith('-') and x[1:].isdigit())
        ]
        
        Length = len(UserList)
        
        if Length > 0:
            Sum = sum(UserList)
            Avarage = Sum / Length 
            Positive = len([n for n in UserList if n > 0])
            Negative = len([n for n in UserList if n < 0])
            Zeros = len([n for n in UserList if n == 0])
            Max = max(UserList)
            Min = min(UserList)
            ReverseUserList = UserList[::-1]
            
            if Length > 1:
                Variance = statistics.variance(UserList)
                Deviation = statistics.stdev(UserList)
            else:
                Variance = "N/A (wymagane min. 2 liczby)"
                Deviation = "N/A (wymagane min. 2 liczby)"

            output_lines = [
                f"Cala lista: {UserList}",
                f"Liczba wszystkich wartosci: {Length}",
                f"Suma wszystkich wartosci: {Sum}",
                f"Srednia wszystkich wartosci: {Avarage}",
                f"Liczba wartości dodatnich: {Positive}",
                f"Liczba wartości ujemnych: {Negative}",
                f"Liczba zer: {Zeros}",
                f"Wartosc najwieksza: {Max}",
                f"Wartosc najmniejsza: {Min}",
                f"Odwrocona lista: {ReverseUserList}",
                f"Wariancja: {Variance}",
                f"Odchylenie standardowe: {Deviation}"
            ]

            print("\n--- WYNIKI ANALIZY ---")
            for line in output_lines:
                print(line)
            print("-------------------------")

            try:
                print("\nPrzygotowywanie wykresów...")

                plt.figure(1) 
                plt.hist(UserList, bins='auto', edgecolor='black', color='skyblue', alpha=0.7)
                plt.title("Histogram wprowadzonych wartości")
                plt.xlabel("Wartość")
                plt.ylabel("Częstotliwość (ilość)")
                plt.grid(True, linestyle='--', alpha=0.6)

                plt.figure(2) 
                kategorie = ['Dodatnie', 'Ujemne', 'Zera']
                wartosci = [Positive, Negative, Zeros]
                plt.bar(kategorie, wartosci, color=['green', 'red', 'gray'])
                plt.title("Liczba wartości dodatnich, ujemnych i zer")
                plt.xlabel("Typ wartości")
                plt.ylabel("Ilość")
                plt.grid(True, axis='y', linestyle='--', alpha=0.6)

                plt.figure(3)
                x_values = range(1, Length + 1) 
                plt.plot(x_values, UserList, marker='o', linestyle='-')
                plt.title("Kolejność wprowadzonych liczb")
                plt.xlabel("Indeks (kolejność wprowadzenia)")
                plt.ylabel("Wartość")
                if Length < 20: 
                    plt.xticks(x_values)
                plt.grid(True, linestyle='--', alpha=0.6)
                
                plt.tight_layout() 
                
                print("Wyświetlanie wykresów... (Zamknij okna wykresów, aby kontynuować program)")
                plt.show()

            except Exception as e:
                print(f"Wystąpił błąd podczas generowania wykresów: {e}")

            zapisz = input("Czy chcesz zapisać wyniki do pliku 'analiza_wynikow.txt'? (t/n): ")
            if zapisz.lower().strip() == 't':
                try:
                    with open("analiza_wynikow.txt", "a", encoding="utf-8") as f:
                        f.write("\n--- NOWA ANALIZA ---\n")
                        for line in output_lines:
                            f.write(line + "\n") 
                    print("Pomyślnie zapisano wyniki do pliku.")
                except Exception as e:
                    print(f"Wystąpił błąd podczas zapisu do pliku: {e}")

        else:
            print("Nie wprowadzono żadnych POPRAWNYCH liczb całkowitych.")
    
    else:
        print("Nie wprowadzono żadnych danych.")

    ponownie = input("\nCzy chcesz spróbować jeszcze raz? (wpisz 'n', aby zakończyć): ")
    if ponownie.lower().strip() == 'n':
        break 

print("Dziękujemy za skorzystanie z programu. Do widzenia!")