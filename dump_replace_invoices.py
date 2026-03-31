from pathlib import Path
text = Path('components/Merchant/InvoicesListPage.tsx').read_text(encoding='utf-8').splitlines()
for i,line in enumerate(text,1):
    if 160 <= i <= 230:
        print(f"{i}: {line}")
