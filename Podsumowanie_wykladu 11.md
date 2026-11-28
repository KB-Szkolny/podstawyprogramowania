# Programowanie obiektowe — skrót wykładu

## 1. Programowanie obiektowe

Programowanie obiektowe (OOP) organizuje program wokół **obiektów**. Obiekt jest uproszczonym modelem wybranego elementu rzeczywistości i zawiera:

- **stan** — informacje, które przechowuje (atrybuty),
- **zachowanie** — czynności, które może wykonać (metody).

Przykład: telewizor może przechowywać informację, czy jest włączony, wybrany kanał i poziom głośności, a jego metody mogą go włączać, wyłączać i zmieniać kanał.

## 2. Klasa i obiekt

- **Klasa** to wzorzec opisujący, jakie dane i działania mają mieć obiekty.
- **Obiekt** to konkretny egzemplarz utworzony na podstawie klasy.
- Z jednej klasy można utworzyć wiele obiektów; każdy ma własne wartości atrybutów.

```python
class Samochod:
    def __init__(self, marka, model):
        self.marka = marka
        self.model = model

    def pokaz_informacje(self):
        print(self.marka, self.model)


auto = Samochod("Toyota", "Corolla")
auto.pokaz_informacje()
```

## 3. Atrybuty, metody i `self`

- **Atrybuty** są zmiennymi przechowywanymi w obiekcie i opisują jego stan, np. `self.marka`.
- **Metody** to funkcje zdefiniowane w klasie; mogą odczytywać lub zmieniać atrybuty oraz wykonywać obliczenia.
- `self` oznacza konkretny obiekt, na którym wywołano metodę. Dzięki niemu każdy obiekt może mieć własne dane.
- Przy wywołaniu metody na obiekcie, np. `auto.pokaz_informacje()`, Python przekazuje ten obiekt jako `self`.

## 4. Konstruktor `__init__`

Metoda `__init__` uruchamia się automatycznie przy tworzeniu obiektu. Najczęściej ustawia jego początkowe atrybuty.

```python
class Kwadrat:
    def __init__(self, bok):
        self.bok = bok

    def pole(self):
        return self.bok * self.bok


kwadrat = Kwadrat(4)
print(kwadrat.pole())  # 16
```

Metoda korzysta z `self.bok`, więc nie trzeba przekazywać długości boku ponownie.

## 5. Stan obiektu i zasady jego zmiany

Stan obiektu może zmieniać się w trakcie działania programu. Zmiany warto wykonywać przez metody, które sprawdzają poprawność danych, zamiast bezpośrednio ustawiać atrybuty.

```python
class Konto:
    def __init__(self):
        self.saldo = 0

    def wplac(self, kwota):
        if kwota > 0:
            self.saldo += kwota

    def wyplac(self, kwota):
        if 0 < kwota <= self.saldo:
            self.saldo -= kwota
```

Metoda pilnuje reguł obiektu — w tym przykładzie nie pozwala wypłacić więcej, niż wynosi saldo.

## 6. Hermetyzacja w praktyce

Hermetyzacja polega na łączeniu powiązanych danych i działań w jednej klasie. Na przykład klasa `TV` przechowuje stan telewizora i udostępnia metody do sterowania nim. Dzięki temu logika dotycząca danego obiektu jest zebrana w jednym miejscu.

## 7. Tekstowa reprezentacja obiektu: `__str__`

Metoda `__str__` określa czytelny tekst wyświetlany po użyciu `print(obiekt)`. Musi zwracać tekst.

```python
class Piosenka:
    def __init__(self, wykonawca, tytul):
        self.wykonawca = wykonawca
        self.tytul = tytul

    def __str__(self):
        return f"{self.wykonawca} — {self.tytul}"


piosenka = Piosenka("Queen", "Bohemian Rhapsody")
print(piosenka)
```

## 8. Moduły i współpraca obiektów

- Definicję klasy można umieścić w osobnym pliku, np. w `tv.py`, a następnie zaimportować: `from tv import TV`.
- Obiekt może przechowywać kolekcję danych, np. listę liczb lub listę kontaktów.
- Obiekty mogą współpracować: `ContactList` może przechowywać wiele obiektów `Contact`.
- Większy program można podzielić na klasy o osobnych odpowiedzialnościach.

## 9. Projektowanie klasy

Przed napisaniem klasy odpowiedz na cztery pytania:

1. Co klasa ma modelować?
2. Jakie dane opisują ten element?
3. Jakie działania powinien wykonywać?
4. Jakie reguły muszą chronić jego stan?

Wybieraj tylko te informacje i działania, które są potrzebne w danym zadaniu.

## 10. Częste błędy początkujących

- Brak `self` przy atrybucie — używaj np. `self.marka = marka`.
- Wywołanie metody na klasie zamiast na obiekcie — zwykle używaj `auto.pokaz_informacje()`.
- Pominięcie nawiasów przy wywołaniu metody — `auto.pokaz_informacje()`.
- Bezpośrednia zmiana stanu z pominięciem reguł — korzystaj z metod sprawdzających dane.
- Umieszczanie zbyt wielu obowiązków w jednej klasie — rozdziel niezależne odpowiedzialności.

## Do zapamiętania

**Klasa** jest wzorcem, a **obiekt** jego konkretnym egzemplarzem. Atrybuty opisują stan, metody — zachowanie, `__init__` przygotowuje nowy obiekt, `self` wskazuje bieżący obiekt, a `__str__` pozwala czytelnie go wyświetlić. Dobrze zaprojektowana klasa łączy powiązane dane i operacje oraz pilnuje reguł swojego stanu.