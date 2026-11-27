# Zadanie 2.1: funkcja wyzszego rzedu min_pts.

# Funkcja zwraca nowa funkcje sprawdzajaca wynik testu.
def min_pts(limit):
    def check(points):
        return points >= limit

    return check


# Tworzymy dwie osobne funkcje oceny dla roznych progow.
print("=== MIN 50 PTS TO PASS ===")
assess_test = min_pts(50)
print(f"52 pts -> {assess_test(52)}")
print(f"39 pts -> {assess_test(39)}")

print("=== MIN 60 PTS TO PASS ===")
assess_test = min_pts(60)
print(f"52 pts -> {assess_test(52)}")
print(f"39 pts -> {assess_test(39)}")
