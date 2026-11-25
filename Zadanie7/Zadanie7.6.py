from itertools import cycle

def ZeroJeden():
    it = cycle([0, 1])

    print(next(it))
    print(next(it))
    print(next(it))

def NESW():
    it = cycle(['N', 'E', 'S', 'W'])
    print(next(it))
    print(next(it))
    print(next(it))
    print(next(it))

def DniTygodnia():
    it = cycle([0, 1, 2, 3, 4, 5, 6])

    print(next(it))
    print(next(it))
    print(next(it))
    print(next(it))
    print(next(it))
    print(next(it))

ZeroJeden()
NESW()
DniTygodnia()