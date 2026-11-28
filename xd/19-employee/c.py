class C:
    def __init__(self):
        # Obiekt przechowuje podstawowe dane pracownika i jego staż.
        self.name = ""
        self.surname = ""
        self.age = 0
        self.seniority = 0

    def __str__(self):
        # Sposób zapisu nazwiska i inicjału zależy od pełnoletności pracownika.
        if self.age >= 18:
            # Dla osoby pełnoletniej nazwisko i inicjał zapisujemy wielkimi literami.
            surname = self.surname.upper()
            initial = self.name[0].upper()
        else:
            # Dla osoby niepełnoletniej używamy małych liter.
            surname = self.surname.lower()
            initial = self.name[0].lower()
        # Łączymy nazwisko, inicjał i staż w jeden krótki napis.
        return surname + initial + str(self.seniority)
