scoreA = 80
scoreB = 90
if scoreA == 60:
    print("合格ラインです!")
elif scoreA >= 70:
    print("良い成績です!")
elif scoreA <= 59:
    print("残念、不合格です...")

if scoreA != scoreB:
    print("scoreAとscoreBは異なる値です。")

if scoreA not in (70, 80, 90):
    print("scoreAは70、80、90のいずれでもありません。")

if scoreB in (80, 90, 100):
    print("scoreBは80、90、100のいずれかの値です。")