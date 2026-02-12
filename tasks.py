#1. Analiza wieku: Napisz program, który pobiera od użytkownika wiek. Używając instrukcji
# if-elif-else , wyświetl jeden z komunikatów: "Niemowlę" (0-1), "Dziecko" (2-12),
# "Nastolatek" (13-17), "Dorosły" (18-64), "Senior" (65+).

def task_1():
    age = int(input("Podaj swój wiek: "))

    if  age <= 1:
        print("Niemowlę")
    elif age <= 12:
        print("Dziecko")
    elif age <= 17:
        print("Nastolatek")
    elif age <= 64:
        print("Dorosły")
    else:
        print("Senior")

# 2. Kalkulator zniżek: Napisz program, który oblicza cenę biletu. Cena bazowa to 100 PLN.
# Jeśli użytkownik jest studentem ( tak/nie ) LUB ma mniej niż 18 lat, przysługuje mu 50%
# zniżki. Użyj operatorów or i and .

def task_2():   
    base_price = 100
    is_student = input("Czy jesteś studentem? (tak/nie): ").lower()
    age = int(input("Podaj swój wiek: "))

    if is_student == "tak" or age < 18:
        final_price = 0.5 * base_price
    else:
        final_price = base_price

    print(f"Cena biletu po zniżce: {final_price} PLN")

# 3. Odliczanie do startu: Użyj pętli while , aby stworzyć program odliczający od 10 do 1. Po
# odliczeniu, poza pętlą, program powinien wyświetlić "Start!".

def task_3():
    countdown = 10

    while countdown > 0:
        print(countdown)
        countdown -= 1

    print("Start!")

# 4. Literowanie słowa: Poproś użytkownika o podanie słowa. Użyj pętli for , aby wyświetlić
# każdą literę tego słowa w osobnej linii, poprzedzoną jej indeksem. Przykład dla "Kot": 0:
# K , 1: o , 2: t .

def task_4():
    word = input("Podaj słowo: ")

    for i, letter in enumerate(word):
        print(f"{i}: {letter}")

# 5. Tabela mnożenia: Napisz program, który używając zagnieżdżonych pętli for (jedna w
# drugiej), wyświetli tabliczkę mnożenia od 1 do 5. (Wskazówka: for i in range(1, 6):
# for j in range(1, 6): ... ).

def task_5():
    for i in range(0,6):
        if i == 0:
            print("X", end=" ")
        else:
            print(f"{i}", end=" ")

        for j in range(1,6):
            if i == 0:
                print(f"{' ' * 4}{j}", end=" ")
            else:
                print(f"{i * j:5}", end=" ")
        print()
        

# 6. Gra "Zgadnij liczbę":
# Program "myśli" o liczbie (np. sekret = 42 ).
# Użyj pętli while True , aby w nieskończoność prosić użytkownika o podanie liczby.
# Wewnątrz pętli, sprawdź, czy podana liczba jest równa sekretnej. Jeśli tak, wyświetl
# gratulacje i użyj break , aby zakończyć grę. Jeśli nie, poinformuj, że to zła liczba.

def task_6():
    secret = 42

    while True:
        guess = int(input("Zgadnij liczbę: "))
        if guess == secret:
            print("Gratulacje! Zgadłeś!")
            break
        else:
            print("To zła liczba. Spróbuj ponownie.")

# 7. Tylko samogłoski: Poproś użytkownika o zdanie. Użyj pętli for oraz instrukcji continue ,
# aby wyświetlić tylko samogłoski z tego zdania. (Wskazówka: if litera not in
# "aeiouy": continue ).

def task_7():
    sentence = input("Podaj zdanie: ")

    for letter in sentence:
        if letter.lower() in "aeiouy":
            print(letter)

# 8. Wyszukiwarka w liście: Stwórz listę imion: imiona = ["Anna", "Jan", "Piotr",
# "Kasia"] . Poproś użytkownika o podanie imienia do wyszukania. Użyj pętli for z
# instrukcją break oraz blokiem else , aby:
# Jeśli imię zostanie znalezione, wyświetlić "Znaleziono!" i przerwać pętlę.
# Jeśli pętla zakończy się bez znalezienia imienia, wyświetlić "Nie znaleziono imienia na
# liście."

def task_8():
    names = ["Anna", "Jan", "Piotr", "Kasia"]
    search_name = input("Podaj imię do wyszukania: ")

    for name in names:
        if search_name == name:
            print("Znaleziono!")
            break
    else:
        print("Nie znaleziono imienia na liście.")

#2 sposób
    # if search_name in names:
    #     print("Znaleziono!")
    # else:
    #     print("Nie znaleziono imienia na liście.")

# 9. Potęgi dwójki: Użyj pętli while i skróconego operatora przypisania *= , aby wyświetlić
# potęgi liczby 2, które są mniejsze niż 1000 (1, 2, 4, 8, ..., 512).

def task_9():
    power_of_two = 1
    while power_of_two < 1000:
        print(power_of_two, end=", ")
        power_of_two *= 2

# 10. Mini-projekt: Prosty kalkulator walut:
# Zdefiniuj kursy w słowniku, np. kursy = {"USD": 4.0, "EUR": 4.3} .
# W pętli while True zapytaj użytkownika o kwotę w PLN i walutę (USD/EUR).
# Użyj if-elif-else , aby sprawdzić wybraną walutę i obliczyć wynik.
# Sformatuj wynik do dwóch miejsc po przecinku, używając f-stringa.
# Zapytaj użytkownika, czy chce kontynuować. Jeśli odpowie "nie", użyj break

def task_10():
    rates = {"USD": 4.0, "EUR": 4.3}

    while True:
        pln = float(input("Podaj kwotę w PLN "))
        currency = input("Podaj walutę: USD albo EUR ").upper()

        if currency in rates:
            final = pln / rates[currency]
            print(f"Wprowadzona kwota {pln:.2f} w PLN to {final:.2f} {currency}")
        else:
            print("Podałeś złą walutę!")
        
        if input("Czy chcesz kontynuowac? Wpisz 'tak' lub 'nie' ") == 'nie':
            break

task_10()