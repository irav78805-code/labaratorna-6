s = input("Введіть рядок: ")

counts = {}

for ch in s:
    if ch in counts:
        counts[ch] += 1
    else:
        counts[ch] = 1

for ch, cnt in counts.items():
    print(f"{ch}, {cnt}")
