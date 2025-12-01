adventures_of_tom_sawer =('Tom gave up the brush with reluctance in his face but alacrity',
                          'in his heart. And while',''
                          'the late steame',
                          '"Big Missouri" worked ....',
                          'and sweated',
                          'in the sun,',
                          'the retired artist sat on a barrel in the .... shade close by, dangled his legs,',
                          'munched his apple, and planned the slaughter of more innocents.',
                          'There was no lack of material;',
                          'boys happened along every little while;',
                          'they came to jeer, but .... remained to whitewash. ....',
                          'By the time Ben was fagged out, Tom had traded the next chance to Billy Fisher for',
                          'a kite, in good repair;',
                          'and when he played',
                          '(out, Johnny Miller bought)',
                          'in for a dead rat and a string to swing it with—and so on, and so on,',
                          'hour after hour. And when the middle of the afternoon came, from being a',
                          'poor poverty, stricken boy in the .... morning, Tom was literally',
                          'rolling in wealth.')

##  ПЕРЕЗАПИСУЙТЕ зміст змінної adwentures_of_tom_sawer у завданнях 1-3
# task 01 ==
#print(*adventures_of_tom_sawer, sep='\n')

# task 02 ==
#cleaned_text = tuple(s.replace('....', ' ') for s in adventures_of_tom_sawer)
#print(*cleaned_text, sep='\n')



# task 03 ==
cleaned_text1 = tuple(s.replace('....', ' ') for s in adventures_of_tom_sawer)
cleaned_text2 = tuple(s.replace('  ', ' ') for s in cleaned_text1)
#print(*cleaned_text2, sep='\n')


# task 04
#full_text = ''.join(adventures_of_tom_sawer)
#count_h = full_text.count('h')

#print('Кількість літер "h" у тексті:', count_h)



# task 05
#full_text = ' '.join(adventures_of_tom_sawer)
#words = full_text.split()
#count_capital = 0
#for word in words:
    #clean_word = word.strip('.,:;"\'!?')

    #if clean_word and clean_word[0].isupper():
        #count_capital += 1
#print(count_capital)


# task 06
##words = full_text.split()

#full_text = ' '.join(adventures_of_tom_sawer)
#words = full_text.split()

#count = 0

#for i, word in enumerate(words, start=1):
    #clean_word = word.strip('.,:;"\'!?')

    #if clean_word == 'Tom':
        #count += 1

        #if count == 2:
            #print('Друге слово "Tom" знаходиться на позиції:', i)
           # break


# task 07
""" Розділіть змінну adwentures_of_tom_sawer по кінцю речення.
Збережіть результат у змінній adwentures_of_tom_sawer_sentences
"""
#adwentures_of_tom_sawer_sentences = None

# task 08
#print(*adventures_of_tom_sawer, sep='\n') #???

# task 09
""" Перевірте чи починається якесь речення з "By the time".
"""
#found = False

#for line in adventures_of_tom_sawer:
    #if line.startswith('By the time'):
        #found = True
        #break

#print('Чи є речення, що починається з "By the time":', found)

# task 10
""" Виведіть кількість слів останнього речення з adwentures_of_tom_sawer_sentences.
"""
last_sentence = adventures_of_tom_sawer[-1]
words = last_sentence.split()
count_words = len(words)
print('Кількість слів в останньому реченні:', count_words)

