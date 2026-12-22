def ab(d, n, mx, v, a, b):
    if d == 3:
        return v[n]

    if mx:
        s = -float("inf")

        for i in range(2):
            x = ab(d+1, n*2+i, False, v, a, b)
            s = max(s, x)
            a = max(a, s)

            if b <= a:
                break
        return s

    else:
        s = float("inf")

        for i in range(2):
            x = ab(d+1, n*2+i, True, v, a, b)
            s = min(s, x)
            b = min(b, s)

            if b <= a:
                break
        return s

v = [3,5,6,9,1,2,0,-1]

r = ab(0, 0, True, v, -float("inf"), float("inf"))

print("Best Value:", r)