from pathlib import Path
lines = Path('public/bon-de-livraison.html').read_text(encoding='utf-8').splitlines()
for i in range(len(lines)-40, len(lines)):
    print(f"{i+1}: {lines[i]}")
