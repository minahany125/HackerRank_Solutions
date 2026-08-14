# Standardize Mobile Number Using Decorators
def wrapper(f):
    def fun(l):
        numbers = []
        for number in l:
            number = number[-10:]
            numbers.append("+91 " + number[:5] + " " + number[5:])
        return f(sorted(numbers))
    return fun
@wrapper
def sort_phone(l):
    print(*sorted(l), sep='\n')
if __name__ == '__main__':
    l = [input() for _ in range(int(input()))]
    sort_phone(l)
