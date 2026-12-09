import string
Name = input()
for i in range(len(Name)):
    if Name[i] in string.ascii_lowercase or Name[i] == '_':
        continue
    else:
        print(f"Неверный символ: {Name[i]}")
        break