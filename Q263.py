def isUgly(n: int) -> bool:
    boo = True

    while boo:
        if n % 2 == 0:
            n = n//2

        elif n % 3 == 0:
            n = n // 3

        elif n % 5 == 0:
            n = n // 5

        else:
            boo = False

    return n == 1


print(isUgly(6))