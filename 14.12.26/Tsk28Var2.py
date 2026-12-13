text = input()
text_lower = text.lower()
alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

def raz_form(n):
    n_abs = n
    if n_abs < 0:
        n_abs = -n_abs
    m100 = n_abs % 100
    if 11 <= m100 <= 19:
        return "раз"
    m10 = n_abs % 10
    if m10 == 1:
        return "раз"
    if 2 <= m10 <= 4:
        return "раза"
    return "раз"

i = 0
while i < 33:
    letter = alphabet[i]
    count = text_lower.count(letter)
    if count > 0:
        print("Буква «", letter, "» встречается ", str(count), " ", raz_form(count))
    i += 1