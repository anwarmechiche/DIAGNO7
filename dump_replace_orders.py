from pathlib import Path
text = Path('components/Merchant/OrdersPage.tsx').read_text(encoding='utf-8').splitlines()
for i,line in enumerate(text,1):
    if 1100 <= i <= 1145:
        print(f"{i}: {line}")
