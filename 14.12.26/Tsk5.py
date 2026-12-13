import math
def min_plus_max():
    mensh = math.inf
    bolsh = -math.inf
    while True:
        a = input()
        if a.isdigit() == True:
            a = float(a)
            if a < mensh:
                mensh = a
            if a > bolsh:
                bolsh = a
        else:
            break
    summ = mensh + bolsh
    return(summ)

print(min_plus_max())