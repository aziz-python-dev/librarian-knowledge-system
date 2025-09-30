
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
    
    parts1 = question.split(' ')
    
    parts2 = []
    for part in parts1:
        part = part.lower()
        part = part.capitalize()
        parts2.append(part)
    
    keywords = []
     
    unknownwords = []
    
    for k in parts2:
        if k in keys:
            keywords.append(k)
        else:
            unknownwords.append(k)
       
    return keywords, unknownwords        
    
def create_dict():
    """Функция create_dict создает словарь."""
    
    dict = {
        'Собака': 'это домашнее животное, одно из наиболее популярных животных-компаньенов.\n'
            'С зоологической точки зрения, собака - плацентарное млекопитающее отряда хищных семейств',
            'Кошка': 'это домашнее животное, одно из наиболее популярных животных-компаньенов \n'
            'которое может мяукать и много спать. С точки зрения научной систематики, домашняя кошка -'
            '\nмлекопитающее семейства кошкачьих отряда хищных.',
            'Попугай': 'это птица которая умеет повторять слова и петь. Существует огромное разнообразие'
            '\nвидов попугаев, насчитывающее сотни, если не тысячи, различных подвидов и разновидностей.',
            'Комьютер':'это электронное устройство для автоматической обработки, хранения и передачи информации\n'
            'под управлением программ. Он выполняет вычисления, логические операции и другие задачи без прямого участия человека.',
            'Гитара':'представляет собой универсальный и многофункциональный музыкальный инструмент, который отличается компактностью'
            '\n и способностью охватывать широкий спектр музыкальных стилей и техник.',
            }

    return dict

def find_values(keywords):
    """
    Функция check_value возвращает словарь
    значений исходя из ключевых слов.
    """
    
    dict = create_dict()
    
    key_val = {}
       
    for key in keywords:
        if key in dict:
            value = dict.get(key, ' ')
            key_val[key] = value
            
    return key_val           

def show_info(key_val, unknownwords):
    """Показать информацию пользователю."""
    for key,val in key_val.items():
        print(f"\t{key} - {val}")
    
    print()
    
    for val in unknownwords:
        print(f"К сожалению я незнаю что такое {val}")

if __name__ == '__main__':
    main()
