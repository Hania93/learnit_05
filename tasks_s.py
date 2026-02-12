# Ćwiczenie S1: Klasyfikator ocen
# Program pyta o ocenę (1-6). Wyświetla słownie: 6 = "celujący", 5 = "bardzo dobry", 4 = "dobry",
# 3 = "dostateczny", 2 = "dopuszczający", 1 = "niedostateczny". Dla innych wartości:
# "Nieprawidłowa ocena".
# Wskazówka: Użyj if/elif/elif/.../else.

def task1():
    grades = {
        6: "celujący",
        5: "bardzo dobry",
        4: "dobry",
        3: "dostateczny",
        2: "dopuszczający",
        1: "niedostateczny"
    }

    grade = int(input("Podaj ocenę: "))

    if grade in range(1,7):
        print(f"Ocena {grade} to {grades[grade]}")
    else:
        print("Nieprawidłowa ocena")

    #print(grades.get(grade, "Nieprawidłowa ocena"))



# Ćwiczenie S2: Suma liczb
# Program pyta użytkownika o liczby w pętli while. Jeśli użytkownik wpisze 0, pętla się kończy i
# program wyświetla sumę wszystkich wpisanych liczb.
# Wskazówka: Zmienna suma = 0 przed pętlą. W pętli: suma += liczba. Warunek zakończenia: if
# liczba == 0: break.

def task2():
    sum_of_numbers = 0
    input_number = 1

    # while input_number != 0:
    #     input_number = input("Podaj liczbę: ")
    #     sum_of_numbers += input_number

    while True:
        input_number = input("Podaj liczbę: ")
        if input_number == 0:
            break
        sum_of_numbers += input_number

# Ćwiczenie S3: Odwrotne literowanie
# Poproś o słowo. Wyświetl jego litery od ostatniej do pierwszej, każdą w osobnej linii z indeksem
# od końca.
# Wskazówka: Użyj slicing \[::-1\] z enumerate(), albo range(len(slowo)-1, -1, -1).

def task3():
    word = input("Wpisz słowo: ")

    for i, ch in enumerate(word[::-1]):
        print(f"index: {i}, znak {ch}")

# Ćwiczenie S4: Trójkąt z gwiazdek
# Wyświetl trójkąt prostokątny z gwiazdek o wysokości 5:
# Wskazówka: Zewnętrzna pętla for i in range(1, 6). Wewnątrz: print("*" * i).

def task4():
    for i in range(1,6):
        print("*"*i)

# Ćwiczenie S5: Filtrowanie liczb
# Program pyta o 5 liczb (pętla for z range). Wyświetla tylko te, które są większe od 10. Użyj
# continue aby pominąć resztę.
# Wskazówka: Jeśli liczba <= 10, użyj continue. W przeciwnym razie wyświetl.

def task5():
    for _ in range(5):
        number = int(input("Podaj liczbę: "))
        if number > 10:
            print(number)

# Ćwiczenie S6: Numerowana lista zakupów
# Użytkownik wpisuje produkty w pętli while True. Wpisanie "koniec" kończy wprowadzanie.
# Program przechowuje produkty w liście i na koniec wyświetla je ponumerowane (enumerate z
# start=1).
# Wskazówka: Pusta lista przed pętlą. W pętli: input, sprawdzenie "koniec", append. Po pętli:
# enumerate.

def task6():
    products_list = []

    while True:
        product = input("Podaj produkt do listy zakupów. Jeśli chcesz zakonczyc wpisz 'koniec' ")

        if product == "koniec":
            break

        products_list.append(product)

    print("Lista zakupów: ")
    for idx, product in enumerate(products_list, start = 1):
        print(f"{idx}. {product}")

# Ćwiczenie S7: Tablica dzielenia
# Wyświetl tablicę dzielenia: dla i od 1 do 5 i j od 1 do 5 wyświetl i/j z dwoma miejscami po
# przecinku. Wyrównaj do ładnej tabelki.
# Wskazówka: Zagnieżdżone pętle jak w sekcji 2.4. Użyj f"{i/j:6.2f}" dla wyrównania.

def task7():
    for i in range(0,6):
        if i == 0:
            print("/", end=" ")
        else:
            print(f"{i}", end=" ")

        for j in range(1,6):
            if i == 0:
                print(f"{' ' * 5}{j}", end=" ")
            else:
                print(f"{i/j:6.2f}", end=" ")
        print()


# Poziom 3: while True, słowniki, złożone scenariusze

# Ćwiczenie S8: Zgadywanka z podpowiedziami
# Rozszerz grę z zadania 6: jeśli strzał za mały — "Za mało!", za duży — "Za dużo!". Dodaj licznik
# prób i wyświetl go po odgadnięciu.
# Wskazówka: Zmienna proby = 0 przed pętlą. W pętli: proby += 1. Użyj if/elif/else zamiast if/else.

def task8():
    secret = 42
    guess = -1
    counter = 0

    while guess != secret:
        guess = int(input("Podaj liczbę: "))
        counter += 1

        if guess == secret:
            print(f"Zgadłeś! Ta liczba to: {secret}. Liczba prób: {counter}")
        elif guess < secret:
            print(f"Za mało!")
        else:
            print(f"Za dużo")    

# Ćwiczenie S9: Mini słownik tłumaczeń
# Utwórz słownik z 5 słowami polskimi jako kluczami i ich angielskimi tłumaczeniami jako
# wartościami. W pętli while True: użytkownik wpisuje polskie słowo, program wyświetla
# tłumaczenie. Wpisanie "quit" kończy program. Jeśli słowa nie ma w słowniku — "Nie znam tego
# słowa".
# Wskazówka: Słownik tlumaczenia = {"kot": "cat", ...}. Sprawdź if slowo in tlumaczenia.

def task9():
    dictionary_pl_en = {
        "kot": "cat",
        "pies": "dog",
        "kura": "hen",
        "królik": "rabbit",
        "krowa": "cow"
    }

    while True:
        pl_word = input("Podaj polskie słowo do przetłumaczenia: ").lower()

        if pl_word == 'quit':
            break
        else:             
            print(f"Tłumaczenie: {dictionary_pl_en.get(pl_word, "Nie znam tego słowa")}")

# 2. sposób
    # while True:
    #     pl_word = input("Podaj polskie słowo do przetłumaczenia: ").lower()

    #     if pl_word == 'quit':
    #         break
    #     elif pl_word not in dictionary_pl_en: 
    #         print("Nie znam tego słowa")
    #     else:
    #         print(f"Tłumaczenie: {dictionary_pl_en[pl_word]}")

# Ćwiczenie S10: Analiza tekstu — statystyki
# Program pyta o zdanie. Zlicza i wyświetla:
# liczbę samogłosek
# liczbę spółgłosek (liter niebędących samogłoskami ani spacjami)
# liczbę spacji
# liczbę cyfr
# Użyj pętli for po znakach zdania i if/elif/else do klasyfikacji każdego znaku.
# •
# •
# •
# •
# Wskazówka: Zmienne licznikowe (samogloski = 0, spolgloski = 0 itd.) przed pętlą. W pętli:
# sprawdź typ znaku i zwiększ odpowiedni licznik.

def task10():
    vowels = 0
    consonants = 0
    spaces = 0
    numbers = 0

    sentence = input("Wpisz zdanie: ")

    for char in sentence:
        if char in "aeiouyęą":
            vowels += 1
        elif char in '0123456789':
            numbers += 1
        elif char in ' ':
            spaces += 1
        else:
            consonants += 1

    print("Liczby znaków  w podanym zdaniu:")
    print(f"Samogłoski: {vowels}")
    print(f"Spółgłoski: {consonants}")
    print(f"Spacje: {spaces}")
    print(f"Cyfry: {numbers}")

task10()