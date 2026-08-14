# Re.findall() & Re.finditer()
import re
s = input()
k = input()
matches = re.finditer(f'(?=({k}))', s)
found = False
for m in matches:
    print((m.start(), m.start() + len(k) - 1))
    found = True
if not found:
    print((-1, -1))
