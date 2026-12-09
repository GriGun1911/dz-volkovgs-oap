ChisloSovetov = int(input())
for i in range(ChisloSovetov):
    Word = input()
    if Word[0:3] == 'Не ':
        p = Word[4:]
    else:
        p = Word
    print(p)