scores: list[float] = [0.95, 0.42, 0.78, 0.31, 0.88]

count: int = 0

for i in scores:
    if i >= 0.7:
        count += 1

print(count)
print(f"{count} out of {len(scores)} predictions are trustworthy")
