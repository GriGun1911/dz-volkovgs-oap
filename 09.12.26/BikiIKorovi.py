Word = input()
Word1 = input()
Biki = 0
Korovi = 0

for i in range(len(Word)):
    for j in range(len(Word1)):
        if Word[i] != Word1[j]:
            continue
        elif i == j and Word[i] == Word1[j]:
            Biki += 1
            continue
        elif Word[i] == Word1[j]:
            Korovi += 1
print(Biki, Korovi)