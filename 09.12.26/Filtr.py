n = int(input())
for i in range(n):
    Word = input()
    if Word[:3] == '%%':
        print(Word[3:])
    elif Word[:5] == '####':
        continue
    else:
        print(Word)