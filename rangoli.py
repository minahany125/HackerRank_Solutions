# Rangoli
def print_rangoli(size):
    width = 4 * n - 3
    lines = []
    for i in range(n):
        s = []
        for j in range(n - 1, i, -1):
            s.append(chr(97 + j))
        for j in range(i, n):
            s.append(chr(97 + j))
        line = "-".join(s)
        lines.append(line.center(width, '-'))
    for line in lines[::-1]:
        print(line)
    for line in lines[1:]:
        print(line)
n = int(input())
print_rangoli(n)
