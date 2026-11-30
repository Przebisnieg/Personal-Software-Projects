# -*- coding: utf-8 -*-

# --- KONFIGURACJA ---
# Zmień poniższe wartości, aby dostosować program do swoich potrzeb.

# 1. NAZWA PLIKU Z WIADOMOŚCIĄ DO ZASZYFROWANIA:
#    Upewnij się, że plik o tej nazwie istnieje w tym samym folderze.
PLIK_WEJSCIOWY = 'wiadomosc.txt'

# 2. NAZWA PLIKU, DO KTÓREGO ZOSTANIE ZAPISANY WYNIK:
#    Jeśli plik nie istnieje, zostanie utworzony. Jeśli istnieje, jego zawartość zostanie nadpisana.
PLIK_WYJSCIOWY = 'zaszyfrowana.txt'

# 3. KLUCZ SZYFROWANIA (SKOK / PRZESUNIĘCIE):
#    To jest liczba, o którą każda litera zostanie przesunięta w alfabecie.
#    Przykład:
#    - Klucz 0: 'a' -> 'a' (bez zmian)
#    - Klucz 1: 'a' -> 'ą'
#    - Klucz 2: 'a' -> 'b'
KLUCZ_SZYFRUJACY = 5

# --- KONIEC KONFIGURACJI ---
# Poniżej znajduje się logika programu. Nie musisz jej zmieniać.


# --- Definicja Alfabetu i Funkcji Szyfrującej ---

ALFABET_MALY = 'aąbcćdeęfghijklłmnńoóprsśtuwyzźż'
ALFABET_DUZY = 'AĄBCĆDEĘFGHIJKLŁMNŃOÓPRSŚTUWYZŹŻ'
DLUGOSC_ALFABETU = len(ALFABET_MALY)

def szyfruj_cezara(tekst, klucz):
    """Szyfruje tekst, przesuwając litery o podany klucz."""
    zaszyfrowany_tekst = ""
    for znak in tekst:
        if znak in ALFABET_MALY:
            indeks = ALFABET_MALY.find(znak)
            nowy_indeks = (indeks + klucz) % DLUGOSC_ALFABETU
            zaszyfrowany_tekst += ALFABET_MALY[nowy_indeks]
        elif znak in ALFABET_DUZY:
            indeks = ALFABET_DUZY.find(znak)
            nowy_indeks = (indeks + klucz) % DLUGOSC_ALFABETU
            zaszyfrowany_tekst += ALFABET_DUZY[nowy_indeks]
        else:
            zaszyfrowany_tekst += znak
    return zaszyfrowany_tekst

# --- Główna Część Programu ---

if __name__ == "__main__":
    print("--- Start programu: Szyfr Cezara ---")
    print(f" Plik wejściowy: {PLIK_WEJSCIOWY}")
    print(f" Plik wyjściowy: {PLIK_WYJSCIOWY}")
    print(f" Klucz szyfrowania: {KLUCZ_SZYFRUJACY}")
    print("-" * 35)

    try:
        # Krok 1: Wczytaj tekst z pliku wejściowego
        print(f" Wczytywanie wiadomości z '{PLIK_WEJSCIOWY}'...")
        with open(PLIK_WEJSCIOWY, 'r', encoding='utf-8') as f:
            oryginalny_tekst = f.read()
        
        # Krok 2: Zaszyfruj wczytany tekst
        print(" Szyfrowanie wiadomości...")
        zaszyfrowany_tekst = szyfruj_cezara(oryginalny_tekst, KLUCZ_SZYFRUJACY)
        
        # Krok 3: Zapisz wynik do pliku wyjściowego
        print(f" Zapisywanie wyniku do '{PLIK_WYJSCIOWY}'...")
        with open(PLIK_WYJSCIOWY, 'w', encoding='utf-8') as f:
            f.write(zaszyfrowany_tekst)

        print("\n🎉 SUKCES! Operacja zakończona pomyślnie.")
        print(f"Sprawdź plik '{PLIK_WYJSCIOWY}', aby zobaczyć zaszyfrowaną wiadomość.")

    except FileNotFoundError:
        print(f"\n❌ BŁĄD: Nie można znaleźć pliku '{PLIK_WEJSCIOWY}'.")
        print("Sprawdź, czy plik o tej nazwie na pewno istnieje w tym samym folderze co program.")
    except Exception as e:
        print(f"\n❌ BŁĄD: Wystąpił nieoczekiwany problem: {e}")