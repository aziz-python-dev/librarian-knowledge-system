
def main():
    string = 'да'
    
    while string.lower() == 'да':
        question = input("Задайте мне какой-нибудь вопрос: ")
        
        keywords, unknownwords = def_words(question)
        
        key_val = find_values(keywords)
        
        show_info(key_val, unknownwords)

        string = input('\nЖелаете ли продолжить? (да/нет) ')
 

def def_words(question):
    """Функция def_words определяет ключевые слова в предложении."""
    
    dict = create_dict()

    keys = dict.keys()

    list = create_list()
    
    parts_1 = [el.strip() for el in question.split()]

    parts_2 = []
    for part in parts_1:
        part = part.lower()
        parts_2.append(part)
    
    parts_3 = []  
    for part in parts_2:
        if part in list:
            pass
        else:
            parts_3.append(part)
            
    keywords = []
    
    unknownwords = []
     
    for k in parts_3:
        if k in keys:
            keywords.append(k)
        else:
            unknownwords.append(k)
       
    return keywords, unknownwords         
    
def create_dict():
    """Функция create_dict создает словарь."""
    
    dict_def = {
            'собака': 'это домашнее животное, одно из наиболее популярных животных-компаньенов.\n'
            'С зоологической точки зрения, собака - плацентарное млекопитающее отряда хищных семейств',
            'кошка': 'это домашнее животное, одно из наиболее популярных животных-компаньенов \n'
            'которое может мяукать и много спать. С точки зрения научной систематики, домашняя кошка -'
            '\nмлекопитающее семейства кошкачьих отряда хищных.',
            'попугай': 'это птица которая умеет повторять слова и петь. Существует огромное разнообразие'
            '\nвидов попугаев, насчитывающее сотни, если не тысячи, различных подвидов и разновидностей.',
            'комьютер':'это электронное устройство для автоматической обработки, хранения и передачи информации\n'
            'под управлением программ. Он выполняет вычисления, логические операции и другие задачи без прямого участия человека.',
            'гитара':'представляет собой универсальный и многофункциональный музыкальный инструмент, который отличается компактностью'
            '\n и способностью охватывать широкий спектр музыкальных стилей и техник.',
            }

    return dict_def

def create_list():
    """Функция create_list создает список для слов конструкторов."""
    
    words_constructors = [
    'что', 'такое', 'зачем', 'для', 'чего', 'как', 'почему', 'когда', 'насколько','зовут','нибудь',
    'потому', 'стоит', 'ли', 'наиболее', 'наименее', 'во', 'сколько', 'кто', 'такой','?', '!', 'нужен',
    'нужно', 'нужна', 'думаешь', 'делаешь', 'ну', 'вот', 'так', 'и', 'далее', 'т.д','интресно', 'делает'
    'узнать', 'подумать', 'мыслить', 'мыслишь', 'будет', 'не', 'увлекательно', 'занимательно',
    ]
        
    return words_constructors 

def find_values(keywords):
    """Возвращает словарь из слов и их значений."""
    dict = create_dict()
    
    key_val = {}
       
    for key in keywords:
        if key in dict:
            value = dict.get(key, ' ')
            key_val[key] = value
            
    return key_val           

def show_info(key_val, unknownwords):
    """Показать информацию пользователю"""
    for key,val in key_val.items():
        print(f"\t{key.capitalize()} - {val}")
    
    print()
    
    for val in unknownwords:
        print(f"К сожалению я незнаю что такое {val}")

if __name__ == '__main__':
    main()
