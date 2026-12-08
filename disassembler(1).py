operation_codes = ['000011rdddddrrrr',
                   '000111rdddddrrrr',
                   '10010110KKddKKKK',
                   '000110rdddddrrrr',
                   '000010rdddddrrrr',
                   '0101KKKKddddKKKK',
                   '0100KKKKddddKKKK',
                   '10010111KKddKKKK',
                   '001000rdddddrrrr',
                   '0111KKKKddddKKKK',
                   '001010rdddddrrrr',
                   '0110KKKKddddKKKK',
                   '001001rdddddrrrr',
                   '1001010ddddd0000',
                   '1001010ddddd0001',
                   '0110KKKKddddKKKK',
                   '0111KKKKddddKKKK',
                   '1001010ddddd0011',
                   '1001010ddddd1010',
                   '001000dddddddddd',
                   '001001dddddddddd',
                   '001011rdddddrrrr',
                   '00000001ddddrrrr',
                   '1110KKKKddddKKKK',
                   '1001000ddddd1100',
                   '1001000ddddd1101',
                   '1001000ddddd1110',
                   '1000000ddddd1000',
                   '1001000ddddd1001',
                   '1001000ddddd1010',
                   '10q0qq0ddddd1qqq',
                   '1000000ddddd0000',
                   '1001000ddddd0001',
                   '1001000ddddd0010',
                   '10q0qq0ddddd0qqq',
                   '1001000ddddd0000kkkkkkkkkkkkkkkk',
                   '1001001rrrrr1100',
                   '1001001rrrrr1101',
                   '1001001rrrrr1110',
                   '1000001rrrrr1000',
                   '1001001rrrrr1001',
                   '1001001rrrrr1010',
                   '10q0qq1rrrrr1qqq',
                   '1000001rrrrr0000',
                   '1001001rrrrr0001',
                   '1001001rrrrr0010',
                   '10q0qq1rrrrr0qqq',
                   '1001001rrrrr0000kkkkkkkkkkkkkkkk',
                   '1001010111001000',
                   '1001000ddddd0100',
                   '1001000ddddd0101',
                   '1001010111101000',
                   '10110PPdddddPPPP',
                   '10111PPrrrrrPPPP',
                   '1001001rrrrr1111',
                   '1001000ddddd1111',
                   '1100kkkkkkkkkkkk',
                   '1001010000001000',
                   '1001010kkkkk110kkkkkkkkkkkkkkkkk',
                   '1101kkkkkkkkkkkk',
                   '1001010100001000',
                   '1001010kkkkk111kkkkkkkkkkkkkkkkk',
                   '1001010100001000',
                   '1001010100011000',
                   '000100rdddddrrrr',
                   '000101rdddddrrrr',
                   '000001rdddddrrrr',
                   '0011KKKKddddKKKK',
                   '1111110rrrrrobbb',
                   '1111111rrrrrobbb',
                   '10011001PPPPPbbb',
                   '10011011PPPPPbbb',
                   '111101kkkkkkk000',
                   '111100kkkkkkk000',
                   '111101kkkkkkk000',
                   '111100kkkkkkk000',
                   '111101kkkkkkk001',
                   '111100kkkkkkk001',
                   '111101kkkkkkk010',
                   '111100kkkkkkk010',
                   '111101kkkkkkk011',
                   '111100kkkkkkk011',
                   '111101kkkkkkk100',
                   '111100kkkkkkk100',
                   '111101kkkkkkk101',
                   '111100kkkkkkk101',
                   '111101kkkkkkk110',
                   '111100kkkkkkk110',
                   '111101kkkkkkk111',
                   '111100kkkkkkk111',
                   '111101kkkkkkksss',
                   '111100kkkkkkksss',
                   '10011010PPPPPbbb',
                   '10011000PPPPPbbb',
                   '000011dddddddddd',
                   '1001010ddddd0110',
                   '000111dddddddddd',
                   '1001010ddddd0111',
                   '1001010ddddd0101',
                   '1001010ddddd0010',
                   '1111101bbbbb0bbb',
                   '1111100bbbbb0bbb',
                   '100101000sss1000',
                   '100101001sss1000',
                   '1001010000001000',
                   '1001010010001000',
                   '1001010000011000',
                   '1001010010011000',
                   '1001010000101000',
                   '1001010010101000',
                   '1001010000111000',
                   '1001010010111000',
                   '1001010001001000',
                   '1001010011001000',
                   '1001010001011000',
                   '1001010011011000',
                   '1001010001101000',
                   '1001010011101000',
                   '1001010001111000',
                   '1001010011111000',
                   '0000000000000000',
                   '1001010110001000',
                   '1001010110101000',
                   '11101111dddd1111']
commands = ['add Rd,Rr',
            'adc Rd,Rr',
            'adiw Rdl,K',
            'sub Rd,Rr',
            'sbc Rd,Rr',
            'subi Rd,K',
            'sbci Rd,K',
            'sbiw Rdl,K',
            'and Rd,Rr',
            'andi Rd,K',
            'or Rd,Rr',
            'ori Rd,K',
            'eor Rd,Rr',
            'com Rd',
            'neg Rd',
            'sbr Rd,K',
            'cbr Rd,K',
            'inc Rd',
            'dec Rd',
            'tst Rd',
            'clr Rd',
            'mov Rd,Rr',
            'movw Rd,Rr',
            'ldi Rd,K',
            'ld Rd,X',
            'ld Rd,X+',
            'ld Rd,-X',
            'ld Rd,Y',
            'ld Rd,Y+',
            'ld Rd,-Y',
            'ldd Rd,Y+q',
            'ld Rd,Z',
            'ld Rd,Z+',
            'ld Rd,-Z',
            'ldd Rd,Z+q',
            'lds Rd,k',
            'st X,Rr',
            'st X+,Rr',
            'st -X,Rr',
            'st Y,Rr',
            'st Y+,Rr',
            'st -Y,Rr',
            'std Y+q,Rr',
            'st Z,Rr',
            'st Z+,Rr',
            'st -Z,Rr',
            'std Z+q,Rr',
            'sts k,Rr',
            'lpm',
            'lpm Rd,Z',
            'lpm Rd,Z+',
            'spm',
            'in Rd,P',
            'out P,Rr',
            'push Rr',
            'pop Rd',
            'rjmp k',
            'ijmp',
            'jmp k',
            'rcall k',
            'icall',
            'call k',
            'ret',
            'reti',
            'cpse Rd,Rr',
            'cp Rd,Rr',
            'cpc Rd,Rr',
            'cpi Rd,K',
            'sbrc Rr,b',
            'sbrs Rr,b',
            'sbic P,b',
            'sbis P,b',
            'brcc k',
            'brcs k',
            'brsh k',
            'brlo k',
            'brne k',
            'breq k',
            'brpl k',
            'brmi k',
            'brvc k',
            'brvs k',
            'brge k',
            'brlt k',
            'brhc k',
            'brhs k',
            'brtc k',
            'brts k',
            'brid k',
            'brie k',
            'brbc s,k',
            'brbs s,k',
            'sbi P,b',
            'cbi P,b',
            'lsl Rd',
            'lsr Rd',
            'rol Rd',
            'ror Rd',
            'asr Rd',
            'swap Rd',
            'bst Rr,b',
            'bld Rd,b',
            'bset s',
            'bclr s',
            'sec',
            'clc',
            'sez',
            'clz',
            'sen',
            'cln',
            'sev',
            'clv',
            'ses',
            'cls',
            'seh',
            'clh',
            'set',
            'clt',
            'sei',
            'cli',
            'nop',
            'sleep',
            'wdr',
            'ser Rd'
            ]
#: 1 0 0 0 0 0 0 0 0 C  9  4  3  4  0  0  0  C  9  4  3  E  0  0  0  C  9  4  3  E  0  0  0  C  9  4  3  E  0  0  8  2
#0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42
def address(strr):
    adrs =  strr[3:7] #Переменная adrs соответсвует 3-6 индексам полученной от пользователя строки
    return adrs #Возвращает результат, например 0000

def big_end(strr):
    little_endian = strr[9:9+kolvobait*2] #Записывает в переменную байты отвечающие за команды
    big_endian = '' #Переменная в которую будет записан результат
    for i in range(0, len(little_endian)-3, 4): #Цикл проходящий по строке с командами с шагом 4, что бы каждая следующая итерация работала со следующей строкой
        big_endian += little_endian[i+2] + little_endian[i+3] + little_endian[i] + little_endian[i+1] #Присвает байты в формате big endian
    return big_endian #Возвращает результат, например 940C0034940C003E940C003E940C003E

def string_splitting(strr):
    commands_in_string = [] #Массив для записи ответа
    i = 0 #Счетчик отвечающий за проверку длины строки
    while i < len(strr): #Цикл проходящий по строке
        command = strr[i:i+4] #Переменная в которую записывается байт
        commands_in_string.append(command) #Запись переменной в массив
        i += 4 #Увеличение счетчика
    return commands_in_string #Возвращает результат, например ['940C', '0034', '940C', '003E', '940C', '003E', '940C', '003E']

def check_mask(code, mask):
    if len(code) != len(mask): #Проверка на совпадение длины двоичного представления слова и длины маски
        return False
    for i in range(len(mask)): #Цикл который проходит по каждому символу маски
        if mask[i] in '01' and code[i] != mask[i]: #Проверка на то что цифра в маске совпадает с цифрой в двоичном представленит слова
            return False
    return True

def command_recognition(commands_in_string):
    command_list = [] #Массив для записи списка комманд
    command_list_bin = [] #Массив для двоичной записи списка комманд
    ads = [] #Список адресов по которым расположенны команды
    com = 0 #Счетчик отвечающий за количество машинных кодов в списке commands_in_string
    a = adrs #Текущий адрес

    while com < len(commands_in_string): #Цикл проходящий по всем машинным кодам
        com_2 = bin(int(commands_in_string[com], 16))[2:].zfill(16) #Переменная в которую записывается двоичная запись 16-ричного машинного кода
        command_found = False #Флаг нахождения команды
        for op in range(len(operation_codes)): #Цикл проходящий по всему массиву operation_codes
            if len(operation_codes[op]) == 16 and all(x in '01' for x in operation_codes[op]): #Проверка на то что код операции состоит только из цифр
                if check_mask(com_2, operation_codes[op]): #Проверка на то что функция check_mask выдает True
                    command_list.append(commands[op]) #Запись найденной команды в массив command_list
                    command_list_bin.append(com_2) #Запись двоичного представления 16-ричного машинного кода в массив command_list_bin
                    ads.append(f'0x{int(a, 16):02X}') #Запись 16-ричного адреса текущей команды в массив ads
                    a = f'0x{int(a, 16) + 2:02X}' #Обновление текущего адреса
                    command_found = True #Обновление флага о том что команда найдена
                    com += 1 #Увеличение счетчика
                    break #Выход из цикла

        if not command_found: #Блок рассматривающий случай если команда соответствует 2-х байтному коду операции, логика дальнейших команд совпадает с блоком выше
            for op in range(len(operation_codes)):
                if len(operation_codes[op]) == 16:
                    if check_mask(com_2, operation_codes[op]):
                        command_list.append(commands[op])
                        command_list_bin.append(com_2)
                        ads.append(f'0x{int(a, 16):02X}')
                        a = f'0x{int(a, 16) + 2:02X}'
                        command_found = True
                        com += 1
                        break

        if not command_found: #Блок рассматривающий случай если команда соответствует 4-х байтному коду операции, логика дальнейших команд совпадает с блоком выше, за исключением того что работа происходит с 4-мя байтами
            if com + 1 < len(commands_in_string):
                second_word = bin(int(commands_in_string[com + 1], 16))[2:].zfill(16)
                com_2 += second_word
                for op in range(len(operation_codes)):
                    if len(operation_codes[op]) == 32:
                        if check_mask(com_2, operation_codes[op]):
                            command_list.append(commands[op])
                            command_list_bin.append(com_2)
                            ads.append(f'0x{int(a, 16):02X}')
                            a = f'0x{int(a, 16) + 4:02X}'
                            command_found = True
                            com += 2
                            break

        if not command_found: #Блок рассматривающий случай если команда не найдена
            command_list.append("unknown")
            com += 1

    return command_list, command_list_bin, ads #Возвращает результат, например ['jmp k', 'jmp k', 'jmp k', 'jmp k'] ['10010100000011000000000000110100', '10010100000011000000000000111110', '10010100000011000000000000111110', '10010100000011000000000000111110'] ['0x00', '0x04', '0x08', '0x0C']


def disassembler(st):
    global adrs #Делает переменную adrs глобальной
    adrs = address(st) #Получает изначальный адрес строки
    be = big_end(st) #Меняет местами байты в машинных кодах
    ss = string_splitting(be) #Разделяет стоку по 2 байта
    raw_commands = command_recognition(ss)[0] #Записывает команды без цифр
    bin_raw_commands = command_recognition(ss)[1] #Двоичная запись этих команд
    ads = command_recognition(ss)[2] #Адреса этих команд
    otwet = [] #Массив для ответа
    
    def all_indexes(strr, letter): #Функция, которая находит индексы определенной буквы в коде операции
        indexes = [] #Массив для записи результата
        for i in range(len(strr)): #Цикл проходящий по каждому символу строки
            if strr[i] == letter: #Проверка на то что символ строки совпадает с нужной буквой
                indexes.append(i) #Запись полученного индекса
        return indexes #Возвращает результат (Массив из индексов)
    
    for com in range(len(raw_commands)): #Цикл проходящий по каждой команде из списка raw_commands
        mask = operation_codes[commands.index(raw_commands[com])] #Получает код операции соответствующей команды
    
        if 'd' in mask and raw_commands[com] not in['ldi Rd,K', 'subi Rd,K', 'sbci Rd,K', 'andi Rd,K', 'ori Rd,K', 'cpi Rd,K', 'movw Rd,Rr', 'adiw Rdl,K', 'sbiw Rdl,K', 'sbr Rd,K', 'cbr Rd,K']: #Работа со стандартным условием d (без исключений)
            indexes = all_indexes(mask, 'd') #Нахождение всех индексов буквы d
            dbin = '' #Строка для двоичной записи
            for i in indexes: #Получение двоичной записи
                dbin += str(bin_raw_commands[com][i])
            d = str(int(dbin, 2)) #Перевод в десятичную систему
            raw_commands[com] = raw_commands[com].replace('Rd', 'R' + d) #Замена буквы на точную цифру
    
        if 'd' in mask and raw_commands[com] in ['ldi Rd,K', 'subi Rd,K', 'sbci Rd,K', 'andi Rd,K', 'ori Rd,K', 'cpi Rd,K', 'sbr Rd,K', 'cbr Rd,K']: #Логика этого и дальнейших блоков аналогичная, отличия лишь в исключениях различных букв и математических операциях при подсчете
            indexes = all_indexes(mask, 'd')
            dbin = ''
            for i in indexes:
                dbin += str(bin_raw_commands[com][i])
            d = str(int(dbin, 2)+16)
            raw_commands[com] = raw_commands[com].replace('Rd', 'R' + d)
    
        if 'r' in mask and raw_commands[com] not in ['movw Rd,Rr']:
            indexes = all_indexes(mask, 'r')
            rbin = ''
            for i in indexes:
                rbin += str(bin_raw_commands[com][i])
            r = str(int(rbin, 2))
            raw_commands[com] = raw_commands[com].replace('Rr', 'R' + r)
    
        if 'd' in mask and raw_commands[com] in ['adiw Rdl,K', 'sbiw Rdl,K']:
            indexes = all_indexes(mask, 'd')
            dbin = ''
            for i in indexes:
                dbin += str(bin_raw_commands[com][i])
            d = str(24 + int(dbin, 2) * 2)
            raw_commands[com] = raw_commands[com].replace('Rdl', 'R' + d)
    
        if 'K' in mask:
            indexes = all_indexes(mask, 'K')
            Kbin = ''
            for i in indexes:
                Kbin += str(bin_raw_commands[com][i])
            K = f'0x{int(Kbin, 2):02X}'
            raw_commands[com] = raw_commands[com].replace('K', K)
    
        if 'd' in mask and raw_commands[com] in ['movw Rd,Rr']:
            indexes = all_indexes(mask, 'd')
            dbin = ''
            for i in indexes:
                dbin += str(bin_raw_commands[com][i])
            d = str(int(dbin, 2) * 2)
            raw_commands[com] = raw_commands[com].replace('Rd', 'R' + d)
    
        if 'r' in mask and raw_commands[com] in ['movw Rd,Rr']:
            indexes = all_indexes(mask, 'r')
            rbin = ''
            for i in indexes:
                rbin += str(bin_raw_commands[com][i])
            r = str(int(rbin, 2) * 2)
            raw_commands[com] = raw_commands[com].replace('Rr', 'R' + r)
    
        if 'P' in mask:
            indexes = all_indexes(mask, 'P')
            Pbin = ''
            for i in indexes:
                Pbin += str(bin_raw_commands[com][i])
            P =  f'0x{int(Pbin, 2):02X}'
            raw_commands[com] = raw_commands[com].replace('P', P)
    
        if 'b' in mask:
            indexes = all_indexes(mask, 'b')
            bbin = ''
            for i in indexes:
                bbin += str(bin_raw_commands[com][i])
            b = str(int(bbin, 2))
            raw_commands[com] = raw_commands[com].replace(',b', f',{b}')
    
        if 'q' in mask:
            indexes = all_indexes(mask, 'q')
            qbin = ''
            for i in indexes:
                qbin += str(bin_raw_commands[com][i])
            q = str(int(qbin, 2))
            raw_commands[com] = raw_commands[com].replace('q', q)
    
        if 'k' in mask and raw_commands[com] in ['rjmp k', 'rcall k']:
            indexes = all_indexes(mask, 'k')
            kbin = ''
            for i in indexes:
                kbin += str(bin_raw_commands[com][i])
            k = int(kbin, 2)
            if k >= 2048:
                k -= 4096
            k = f'0x{int(ads[com], 16) + 2 + (k*2):02X}'
            raw_commands[com] = raw_commands[com].replace('k', k)
    
        if 'k' in mask and raw_commands[com] in ['brbc s,k', 'brbs s,k', 'brcc k', 'brcs k', 'brsh k', 'brlo k', 'brne k', 'breq k', 'brpl k', 'brmi k', 'brvc k', 'brvs k', 'brge k', 'brlt k', 'brhc k', 'brhs k', 'brtc k', 'brts k', 'brid k', 'brie k']:
            indexes = all_indexes(mask, 'k')
            kbin = ''
            for i in indexes:
                kbin += str(bin_raw_commands[com][i])
            k = int(kbin, 2)
            if k >= 64:
                k -= 128
            k = f'0x{int(ads[com], 16) + 2 + (k*2):02X}'
            raw_commands[com] = raw_commands[com].replace('k', k)
    
        if 'k' in mask and raw_commands[com] in ['jmp k', 'call k']:
            indexes = all_indexes(mask, 'k')
            kbin = ''
            for i in indexes:
                kbin += str(bin_raw_commands[com][i])
            k = int(kbin, 2)
            k = f'0x{k*2:02X}'
            raw_commands[com] = raw_commands[com].replace('k', k)
    
        if 'k' in mask and raw_commands[com] in ['lds Rd,k', 'sts k,Rr']:
            indexes = all_indexes(mask, 'k')
            kbin = ''
            for i in indexes:
                kbin += str(bin_raw_commands[com][i])
            k = int(kbin, 2)
            k = f'0x{k:02X}'
            raw_commands[com] = raw_commands[com].replace('k', k)
    
        if 's' in mask:
            indexes = all_indexes(mask, 's')
            sbin = ''
            for i in indexes:
                sbin += str(bin_raw_commands[com][i])
            s = str(int(sbin, 2))
            raw_commands[com] = raw_commands[com].replace(' s', f' {s}')
    
        otwet.append(raw_commands[com])
    
    print(otwet) #Выводит ответ

while True: #Бесконечный цикл осуществляющий непрерываемую работу программы, остановить выполнение можно написав слово exit
    kolvobait = int(input('сколько байт? ')) #Команда спрашивающая сколько байт в строке
    st = input('Напишите строку ') #Ввод разбираемой строки
    if st.lower() == 'exit': #Проверка на ввод слова exit для остановки выполнения программы
        break
    disassembler(st) #Вызов функции disassembler
