from pathlib import Path
from random_msgs import *
import json, sys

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
        parts1 = [el.replace(',', '').lower() if ',' in el else el.lower() for el in question.split()]      
        
        parts = [el for el in parts1 if el not in cr_list()]      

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
    path = Path('library.json')
    contents = path.read_text()
    dict_def = json.loads(contents)

    return dict_def

def cr_list():
    """Функция cr_list создает список для слов конструкторов."""
    path = Path('fillers.json')
    contents = path.read_text()
    words_constructors = json.loads(contents)
              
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
    path = Path('library.json')
    contents = path.read_text()
    dict_ks = json.loads(contents)
        
    for key in unknownwords:
        print(f'\n{random_msg4()}', key.capitalize())
        answer = input(f"Хотите рассказать мне что такое '{key.capitalize()}'? (да/нет) ")
        if answer.lower() == 'да':
            print(f"{random_msg5()} '{key.capitalize()}'")
            dict_ks[key] = input(f"Определение слову '{key.capitalize()}': ")
            print(random_msg6())
        else:
            print(random_msg7())
    
    path = Path('library.json')
    contents = json.dumps(dict_ks)
    path.write_text(contents)
        
if __name__ == '__main__':
    main()