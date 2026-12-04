# Programowanie funkcyjne — skrót wykładu

## 1. Czym jest programowanie funkcyjne?

Programowanie funkcyjne (FP) to jeden ze sposobów organizowania programu. Obliczenia są opisywane jako przekształcanie danych przez funkcje:

```text
dane wejściowe -> funkcja -> wynik
```

Python obsługuje kilka stylów programowania, między innymi proceduralny, obiektowy i funkcyjny. FP koncentruje się na tym, jak przekształcić wartości, a nie na zmianie stanu programu krok po kroku.

## 2. Najważniejsze założenia

- **Funkcja czysta** zwraca ten sam wynik dla tych samych argumentów i nie wywołuje efektów ubocznych.
- **Efekt uboczny** to działanie wykraczające poza zwracanie wyniku, np. wyświetlenie tekstu, odczyt danych od użytkownika, zapis do pliku lub zmiana globalnej zmiennej.
- **Niemutowalność** oznacza, że zamiast zmieniać istniejące dane, tworzymy nowe. Ułatwia to śledzenie przepływu danych.
- **Funkcje pierwszej klasy** są wartościami — można przypisać je do zmiennej, przekazać jako argument lub zwrócić z innej funkcji.
- **Funkcja wyższego rzędu** przyjmuje inną funkcję jako argument albo zwraca funkcję.
- **Rekurencja** polega na rozwiązywaniu problemu przez wywoływanie funkcji z poziomu tej samej funkcji.

```python
def podwoj(liczba):
    return liczba * 2


operacja = podwoj
print(operacja(5))  # 10
```

## 3. Funkcje lambda

`lambda` tworzy krótką, anonimową funkcję. Jej postać to:

```python
lambda argumenty: wyrażenie
```

Przykład funkcji obliczającej średnią dwóch liczb:

```python
srednia = lambda a, b: (a + b) / 2
print(srednia(10, 20))  # 15.0
```

Lambdy są przydatne, gdy prosta funkcja jest potrzebna lokalnie, np. jako argument innej funkcji. Jeśli logika staje się dłuższa lub trudna do zrozumienia, lepiej użyć zwykłej funkcji z `def`.

## 4. Funkcje wyższego rzędu

Funkcja może przyjąć inną funkcję jako argument:

```python
def zastosuj(dzialanie, wartosc):
    return dzialanie(wartosc)


wynik = zastosuj(lambda x: x * 2, 7)
print(wynik)  # 14
```

Może też zwrócić funkcję. Funkcja wewnętrzna może pamiętać wartość przekazaną wcześniej:

```python
def minimum_punktow(limit):
    def sprawdz(punkty):
        return punkty >= limit
    return sprawdz


zaliczenie = minimum_punktow(50)
print(zaliczenie(52))  # True
```

## 5. Sortowanie z funkcją kluczową

Funkcja `sorted()` może otrzymać argument `key`, który określa, według czego sortować. Poniższy przykład sortuje imiona według długości:

```python
imiona = ["James", "Emily", "William", "Olivia"]
posortowane = sorted(imiona, key=lambda imie: len(imie))
```

`sorted()` zwraca nową posortowaną listę i nie zmienia oryginalnej kolekcji.

## 6. Przetwarzanie danych: `map()`, `filter()` i `reduce()`

Typowy potok przetwarzania może wyglądać tak:

```text
dane -> map -> filter -> reduce -> wynik
```

| Funkcja | Pytanie | Działanie |
|---|---|---|
| `map()` | Jak przekształcić każdy element? | Zwraca wynik przekształcenia dla każdego elementu. |
| `filter()` | Które elementy pozostawić? | Zachowuje elementy spełniające warunek. |
| `reduce()` | Jak połączyć elementy? | Łączy wiele wartości w jedną. |

### `map()` — przekształcanie każdego elementu

`map(funkcja, kolekcja)` stosuje funkcję do każdego elementu. Często wynik zamienia się na listę za pomocą `list()`:

```python
liczby = [1, 2, 3, 4]
kwadraty = list(map(lambda x: x * x, liczby))
print(kwadraty)  # [1, 4, 9, 16]
```

`map()` nadaje się do zadań, w których każdemu elementowi wejściowemu odpowiada element wynikowy, np. przeliczania walut lub obliczania długości słów.

### `filter()` — wybieranie elementów

`filter(warunek, kolekcja)` zachowuje tylko te elementy, dla których funkcja zwraca `True`:

```python
liczby = [2, 7, 4, 9, 10]
parzyste = list(filter(lambda x: x % 2 == 0, liczby))
print(parzyste)  # [2, 4, 10]
```

Używaj `filter()`, gdy chcesz wybrać elementy spełniające warunek, np. prędkości powyżej limitu lub oceny różne od `2.0`.

### `reduce()` — łączenie wartości

`reduce()` znajduje się w module `functools`. Łączy kolejne elementy, używając funkcji przyjmującej dwie wartości, i zwraca jeden wynik:

```python
from functools import reduce

liczby = [1, 2, 3, 4, 5]
suma_liczb = reduce(lambda x, y: x + y, liczby)
print(suma_liczb)  # 15
```

Przykładowe kroki sumowania to `1 + 2`, potem wynik `3 + 3`, następnie `6 + 4` i `10 + 5`.

Funkcje można łączyć — najpierw wybrać parzyste liczby, a następnie je zsumować:

```python
from functools import reduce

liczby = [2, 4, 6, 3, 7, 5]
parzyste = filter(lambda x: x % 2 == 0, liczby)
wynik = reduce(lambda x, y: x + y, parzyste)
print(wynik)  # 12
```

## 7. Na co uważać?

- `map()` i `filter()` zwracają iterowalne wyniki; użyj `list(...)`, jeśli potrzebujesz listy.
- `map()` przekształca elementy, a `filter()` je wybiera — nie myl ich zastosowań.
- Przed użyciem `reduce()` zaimportuj tę funkcję: `from functools import reduce`.
- Zamieniaj dane wejściowe na odpowiedni typ, zanim wykonasz obliczenia.
- Nie zapisuj złożonej logiki w lambdzie — nazwij ją w zwykłej funkcji.
- Krótszy zapis nie zawsze jest czytelniejszy; wybieraj rozwiązanie łatwe do zrozumienia.

## Do zapamiętania

W programowaniu funkcyjnym funkcje służą do czytelnego przekształcania danych. `map()` przekształca każdy element, `filter()` wybiera elementy spełniające warunek, a `reduce()` łączy wartości w jeden wynik. Lambdy pozwalają krótko zapisać proste funkcje, natomiast funkcje czyste i unikanie niepotrzebnych zmian stanu ułatwiają testowanie oraz zrozumienie programu.