import pickle, random, sys

def main():
    string = 'да'
    
    while string.lower() == 'да':
        
        question = input(random_msg1())
        if question.lower() == 'да':
            continue
        elif question.lower() == 'нет':
            break
        
        keywords, unknownwords = def_words(question)
        
        key_val = find_values(keywords)
        
        show_info(key_val)
        
        learn_def(unknownwords)        
        
        string = input(random_msg2())
    else:
        print(random_msg3())


def def_words(question):
    """Функция def_words определяет ключевые слова в предложении."""
    try:          
        parts1 = [el.lower() for el in question.split()]
        parts2 = []
        for part in parts1:
            if ',' in part:
                part = part.replace(',', '')
                parts2.append(part)
            else:
                parts2.append(part)          
        
        parts2 = [el for el in parts2 if el not in cr_list()]      

        keywords = [k for k in parts2 if k in cr_dict().keys()]

        unknownwords = [n for n in parts2 if n not in cr_dict().keys()]
        
    except FileNotFoundError:
        sys.exit('Файл не найден!')
    except UnboundLocalError:
        sys.exit('Не удалось определить значения!')
    except:
        print('Возникла неизвестная ошибка!')

        
    return keywords, unknownwords  
        
    return keywords, unknownwords      
    
def cr_dict():
    """Функция cr_dict создает словарь."""
    with open('dict_def.dat', 'rb') as f:
        dict_def = pickle.load(f)

    return dict_def

def cr_list():
    """Функция cr_list создает список для слов конструкторов."""
    with open('words_list.dat', 'rb') as f:
        words_constructors = pickle.load(f)
        
    return words_constructors 

def find_values(keywords):
    """Функция check_keywords возвращает список значений исходя из ключевых слов."""       
    key_val = {k:cr_dict().get(k) for k in keywords if k in cr_dict()}
            
    return key_val           

def show_info(key_val):
    """Показывает информацию пользователю."""
    for key,val in key_val.items():
        print(f"\t{key.capitalize()} - {val}")
    
def learn_def(unknownwords):
    """Функция learn_def просит у пользователя дать определения неопознанным словам."""
    with open('dict_def.dat', 'rb') as f:
        dict_ks = pickle.load(f)  
    
    for key in unknownwords:
        print(f'\n{random_msg4()}', key.capitalize())
        answer = input(f"Хотите рассказать мне что такое '{key.capitalize()}'? (да/нет) ")
        if answer.lower() == 'да':
            print(random_msg5(), key.capitalize())
            dict_ks[key] = input(f"Определение слову '{key.capitalize()}': ")
            print(random_msg6())
        else:
            print(random_msg7())
     
    with open('dict_def.dat', 'wb') as f:
        pickle.dump(dict_ks, f)
    
def random_msg1():
    msgs1 = ['Задайте мне какой-нибудь вопрос: ', 'Задайте интересующий вопрос: ',
             'Хотите спросить что нибудь? ', 'Хотите узнать что нибудь от меня? ',
             'Спросите меня о ком или о чем нибудь: ', 'Скажите то что вас интересует: ',
             'Желаете ли узнать что-то или нет? ', 'Вам что нибудь интересно? ',
             'Скажите то что вас интересует и я постораюсь на это ответить если смогу: ',
             'Расскажите то что вам интересно и я постораюсь на это ответить если смогу: ',
             'Спрашивайте не стесняясь: ', 'Спросите то что интересно узнать: ', 'Вопросики? ']
    msg1 = random.choice(msgs1)
    return msg1

def random_msg2():
    msgs2 = ['\nЖелаете ли продолжить? (да/нет) ', '\nХотите продолжить? (да/нет) ',
             '\nЕсли хотите продолжить напишите (да) если не хотите напишите (нет) ',
             '\nЕсли вам хочется продолжить ответьте (да) если же нет ответьте (нет) ',
             '\nСогласны ли вы продолжить? (да/нет) ', '\nПродолжим? (да/нет) ',]
    msgs2 = random.choice(msgs2)
    return msgs2

def random_msg3():
    msgs3 = ['Чтож с вами было интересно поболтать', 'Хорошо, это был интересный разговор',
             'Спасибо, за диалог', 'С вами было весело', 'Буду ждать следуюущий встрече',
             'Возвращайтесь', 'Спасибо что уделили свое время', 'Спасибо за обратною связь',
             'До встречи',]
    msg3 = random.choice(msgs3)
    return msg3

def random_msg4():
    msgs4 = ['К сожалению я незнаю что такое', 'Этого я незнаю, поделитесь со мной что такое ',
             'Это слово мне неизвестно, поделитесь со мной что такое ',
             'Было бы интересно узнать что такое ', 'Расскажите мне что такое ',
             'Хотелось бы узнать что такое ', 'Прошу поделитесь со мной информацией об ',]
    msg4 = random.choice(msgs4)
    return msg4

def random_msg5():
    msgs5 = ['Тогда дайте определение этому слову', 'Тогда что обозначает слово',
             'Интересно узнать что же такое', 'Интересно что это слово значит',
             'Расскажите мне пожалуста что означает это слово', 'Было бы интересно узнать что такое',]
    msg5 = random.choice(msgs5)
    return msg5    

def random_msg6():
    msgs6 = ['Спасибо что поделились со мной информацией я ее обязательно не забуду!', 'Спасибо, за обратную связь',
             'Спасибо за инфорамацию', 'Спасибо, постараюсь запомнить', 'Спасбо, следущий раз уже буду знать что это',
             'Спасибо', 'Следующий раз буду знать это и это благодаря вам', 'Было очень познаватель узнать что это',
             'Было очень интерсно узнать что это', 'Было очень интересно узнать что это, благодарю за информацию']
    msg6 = random.choice(msgs6)
    return msg6

def random_msg7():
    msgs7 = ['Чтож, если захотите поделиться обязательно сообщите', 'Видимо так и останусь в невединии',
             'Чтож, было бы интересно узнать что это', 'Надеюсь когда нибудь узнаю что это такое',
             'Если захотите сообщить возвращайтесь', 'Спасибо за обратную связь']
    msg7 = random.choice(msgs7)
    return msg7

if __name__ == '__main__':
    main()
