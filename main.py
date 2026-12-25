LINE = 'I swore off sugar in January, then celebrated surviving January 1st with the emergency chocolate I had hidden in my sock drawer.'

print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
