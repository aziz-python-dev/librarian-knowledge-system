import pickle, sys

def main():
    string = 'да'
    
    while string.lower() == 'да':
        question = input("Задайте мне какой-нибудь вопрос: ")
        
        keywords, unknownwords = def_words(question)
        
        key_val = find_values(keywords)
        
        show_info(key_val)
        
        learn_def(unknownwords)        
        
        string = input('\nЖелаете ли продолжить? (да/нет) ')
 

def def_words(question):
    """
    Функция def_keywords определяет ключевые слова в предложении.
    """               
    try:
        parts = [el.lower() for el in question.split()]
        parts = [el for el in parts if el not in cr_list()]      
                
        keywords = [k for k in parts if k in cr_dict().keys()]
        
        unknownwords = [n for n in parts if n not in cr_dict().keys()]
    except FileNotFoundError:
        sys.exit('Файл не найден!')
    except UnboundLocalError:
        sys.exit('Не удалось определить значения!')
    except:
        print('Возникла неизвестная ошибка!')
    
    return keywords, unknownwords       
    
def cr_dict():
    """Функция cr_dict создает словарь."""
    output_file = open('dict_def.dat', 'rb')
    dict_def = pickle.load(output_file)
    output_file.close()

    return dict_def

def cr_list():
    """Функция create_list создает список для слов конструкторов."""
    
    words_constructors = [
    'что', 'такое', 'зачем', 'для', 'чего', 'как', 'почему', 'когда', 'насколько','зовут','нибудь',
    'потому', 'стоит', 'ли', 'наиболее', 'наименее', 'во', 'сколько', 'кто', 'такой','?', '!', 'нужен',
    'нужно', 'нужна', 'думаешь', 'делаешь', 'ну', 'вот', 'так', 'и', 'далее', 'т.д','интресно', 'делает'
    'узнать', 'подумать', 'мыслить', 'мыслишь', 'будет', 'не', 'увлекательно', 'занимательно',
    ]
    
    return words_constructors 

def find_values(keywords):
    """
    Функция find_values возвращает список
    значений исходя из ключевых слов.
    """    
    key_val = {k:cr_dict().get(k) for k in keywords if k in cr_dict()}
            
    return key_val           

def show_info(key_val):
    """Показывает информацию пользователю."""
    for key,val in key_val.items():
        print(f"\t{key.capitalize()} - {val}")
    
def learn_def(unknownwords):
    """Функция learn_def просит у пользователя дать определения неопознанным словам."""
    
    input_file = open('dict_def.dat', 'rb')
    dict_ks = pickle.load(input_file)
    input_file.close()      
    
    for key in unknownwords:
        print(f"К сожалению я незнаю что такое '{key.capitalize()}'")
        answer = input(f"Хотите рассказать мне что такое '{key.capitalize()}'? (да/нет) ")
        if answer.lower() == 'да':
            print(f"Тогда дайте определение этому слову '{key.capitalize()}'")
            dict_ks[key] = input(f"Определение слову '{key.capitalize()}': ")
            print('Спасибо что поделились со мной информацией я ее обязательно не забуду!')
        elif answer.lower() == 'нет':
            print('Чтож, если захотите поделиться обязательно сообщите')
     
    output_file = open('dict_def.dat', 'wb')
    pickle.dump(dict_ks, output_file)
    output_file.close()            

if __name__ == '__main__':
    main()