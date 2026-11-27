# Zadanie 6.7: suma punktow skoczka po odrzuceniu min i max.

players = [
    (17, 15, 16, 17, 15),
    (16, 18, 19, 17, 19),
    (19, 15, 15, 19, 18),
    (18, 17, 19, 15, 16),
]

# Lambda usuwa sumowaniem dwie skrajne oceny: sum(all) - min(all) - max(all).
final_scores = list(
    map(lambda scores: sum(scores) - min(scores) - max(scores), players)
)

print(final_scores)
