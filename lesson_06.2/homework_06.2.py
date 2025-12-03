word = input("Введіть слово з літерою 'h': ")

while 'h' not in word.lower():
    word = input("У слові немає літери 'h'. Спробуйте ще раз: ")

print("Слово з літерою 'h' введено.")