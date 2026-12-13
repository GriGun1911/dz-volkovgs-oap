def ploshad(x1, y1, x2, y2, x3, y3):
    S = 0.5 * abs((x1 * (y2 - y3)) + (x2 * (y3 - y1)) + (x3 * (y1 - y2)))
    print(S)
    return S

x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())
x3= int(input())
y3 = int(input())
ploshad(x1, y1, x2, y2, x3, y3)