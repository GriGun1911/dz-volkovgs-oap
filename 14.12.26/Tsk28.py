text = input()
alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
i = 0
while i < len(alphabet):
    letter = alphabet[i]
    count = 0
    j = 0
    while j < len(text):
        ch = text[j]
        if 'А' <= ch <= 'Я' or ch == 'Ё':
            ch = chr(ord(ch) + 32)
        if ch == letter:
            count += 1
        j += 1
    if count > 0:
        if count % 10 == 1 and count % 100 != 11:
            word = "раз"
        elif count % 10 >= 2 and count % 10 <= 4 and (count % 100 < 10 or count % 100 >= 20):
            word = "раза"
        else:
            word = "раз"

        print("Буква",letter,"встречается",str(count),word)
    i += 1