# "I like apples" satrida "apples" so'zini "bananas" so'ziga almashtiring va chop eting.
# output: I like bananas
matn="I like apples"
print(matn.replace("apples", "bananas"))
# "Hello, world!" satrining 7 dan 12-gacha bo'lgan qismini oling va chop eting.
# output: world
satr= "Hello, world"
print(satr[7:12])
# input() orqali kiritilgan sonning ildiz ostini aniqlovchi dastur tuzing
# input: number = 25
# output: 25 sonining ildiz osti = 5.0
import math
a=int(input("Son kiriting: "))
a=math.sqrt(25)
print(a, math.sqrt)
# Foydalanuvchi yoshini kiriting va uni bolalar, o'smirlar va kattalar sifatida tasniflang. 13 yoshdan kichiklar bola, 13 va 18 yosh oraliqg’idagilar o’smir va 18yoshdan kattalar katta yoshli bo’lishi kerak
# input: yosh = 15
# output: Siz o’smir yoshdasiz
yosh=int(input("Yosh kiriting: "))
print(yosh)
if yosh < 13:
    print("Sen hali bolasan")
elif yosh > 13 and yosh < 18:
    print("Sen o'smir yoshdasan")
else:
    print("Siz kattasiz")
# Foydalanuvchi kiritgan oy raqamiga qarab, o'quv yilining qaysi fasliga kirishini aniqlang.
# input: 11
# output: Kuz fasli
oylar = int(input("Oy raqamini kiriting: "))
if oylar in(12, 1, 2):
    print("qish fasli")
elif oylar in(3, 4, 5):
    print("bahor fasli")
elif oylar in(6, 7, 8):
    print("yoz fasli")
elif oylar in(9, 10, 11):
    print("kuz fasli")
else:
    print("Bu oyda fasl yoq!")