import os
import re
pattern=re.compile(r"supabase\.from\('orders'", re.I)
for root, dirs, files in os.walk('components/Merchant'):
    for f in files:
        if f.endswith('.tsx'):
            path=os.path.join(root,f)
            try:
                with open(path,'r',encoding='utf-8') as fh:
                    text=fh.read()
            except UnicodeDecodeError:
                continue
            if pattern.search(text):
                print(path)
