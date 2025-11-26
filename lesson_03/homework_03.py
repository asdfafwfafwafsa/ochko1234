#taks 1

alice_in_wonderland = (
    "Would you tell me, please, which way I ought to go from here?\n"
    "That depends a good deal on where you want to get to, said the Cat.\n"
    "I don't much care where — said Alice.\n"
    "Then it doesn't matter which way you go, said the Cat.\n"
    "— so long as I get somewhere, Alice added as an explanation.\n"
    "Oh, you're sure to do that, said the Cat, if you only walk long enough."
)

print(alice_in_wonderland)

# task 02 == Знайдіть та відобразіть всі символи одинарної лапки (') у тексті
# task 03 == Виведіть змінну alice_in_wonderland на друк


"""
    # Задачі 04 -10:
    # Переведіть задачі з книги "Математика, 5 клас"
    # на мову пітон і виведіть відповідь, так, щоб було
    # зрозуміло дитині, що навчається в п'ятому класі
"""
# task 04
"""
Площа Чорного моря становить 436 402 км2, а площа Азовського
моря становить 37 800 км2. Яку площу займають Чорне та Азов-
ське моря разом?
"""

Square_Black_sea = 436402
Square_Azov_sea = 37800
Square_sea_together = Square_Black_sea + Square_Azov_sea
print(Square_sea_together)


#task 05

"""
Мережа супермаркетів має 3 склади, де всього розміщено
375 291 товар. На першому та другому складах перебуває
250 449 товарів. На другому та третьому – 222 950 товарів.
Знайдіть кількість товарів, що розміщені на кожному складі.

"""


Supermarket_together = 375291
Supermarket_1_and_Supermarket_2 = 250449
Supermarket_2_and_Supermarket_3 = 222950
Supermarket_3 = Supermarket_together - Supermarket_1_and_Supermarket_2
Supermarket_1 = Supermarket_together - Supermarket_2_and_Supermarket_3
Supermarket_2 = Supermarket_2_and_Supermarket_3 - Supermarket_3
print("Супермаркет 1 =", Supermarket_1)
print("Супермаркет 2 =", Supermarket_2)
print("Супермаркет 3 =", Supermarket_3)









# task 06
"""
Михайло разом з батьками вирішили купити комп’ютер, ско-
риставшись послугою «Оплата частинами». Відомо, що сплачу-
вати необхідно буде півтора року по 1179 грн/місяць. Обчисліть
вартість комп’ютера.
"""


Cost = 1179 * 6
print(Cost)



# task 07
"""
Знайди остачу від діленя чисел:
a) 8019 : 8     d) 7248 : 6
b) 9907 : 9     e) 7128 : 5
c) 2789 : 5     f) 19224 : 9
"""

print("a = ", 8019 % 8)
print("b = ", 9907 % 9)
print("c = ", 2789 % 5)
print("d = ", 7248 % 6)
print("e = ", 7128 % 5)
print("f = ", 19224 % 9)

# task 08
"""
Іринка, готуючись до свого дня народження, склала список того,
що їй потрібно замовити. Обчисліть, скільки грошей знадобиться
для даного її замовлення.
Назва товару    Кількість   Ціна
Піца велика     4           274 грн
Піца середня    2           218 грн
Сік             4           35 грн
Торт            1           350 грн
Вода            3           21 грн

"""

Big_pizza = 4 * 274
Medium_pizza = 2 * 218
Juice = 4 * 35
Cake = 1 * 350
Water = 3 * 21
print(Big_pizza+Medium_pizza+Juice+Cake+Water)







# task 09
"""
Ігор займається фотографією. Він вирішив зібрати всі свої 232
фотографії та вклеїти в альбом. На одній сторінці може бути
розміщено щонайбільше 8 фото. Скільки сторінок знадобиться
Ігорю, щоб вклеїти всі фото?
"""

list = 232/8
print(list)



# task 10
"""
Родина зібралася в автомобільну подорож із Харкова в Буда-
пешт. Відстань між цими містами становить 1600 км. Відомо,
що на кожні 100 км необхідно 9 літрів бензину. Місткість баку
становить 48 літрів.
1) Скільки літрів бензину знадобиться для такої подорожі?
2) Скільки щонайменше разів родині необхідно заїхати на зап-
равку під час цієї подорожі, кожного разу заправляючи пов-
ний бак?
"""
#1

gas = 1600 / 100 * 9
print("бенизну знадобиться = ", gas)


#2

all_gas = gas / 48

print("заправок знадобиться = ", all_gas)
