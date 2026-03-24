from supplements import *

def LZ77_encoding(charset: str, buff_size: int, Ms: int, is_testing = False):

    
    result = ''
    buffer = ''
    symbol_index = 0

    while symbol_index < len(charset):

        counter = 0
        repeat_index = 0
        more_symbols = ''
        
        buffer = charset[max(0, symbol_index - buff_size) : symbol_index]
        
        symbol = charset[symbol_index : symbol_index + Ms]
        symbol_result = symbol

        #print('sym', binary_to_hex(symbol), binary_to_hex(buffer) if len(buffer) > 0 else '')

        for search_index in range(0, len(buffer), Ms):

            counter_temp = 0
            shift = 0
            more_symbols_temp = ''
            symbol_temp = symbol
            symbol_result = symbol

            if buffer[search_index : search_index + Ms] == symbol:

                repeat_index_temp = len(buffer) - search_index

                while symbol_temp == buffer[(search_index + shift) % len(buffer) : \
                                       (search_index + shift) % len(buffer) + Ms]:
                    counter_temp += 1
                    shift += Ms

                    more_symbols_temp += symbol_temp

                    symbol_temp = charset[symbol_index + shift : symbol_index + Ms + shift]

                    #if len(more_symbols_temp) >= len(buffer):
                    #    break
                    '''
                    print(shift, binary_to_hex(symbol_temp), binary_to_hex(buffer[(search_index + shift) % len(buffer) : \
                                       (search_index + shift) % len(buffer) + Ms]), '###', 
                                       binary_to_hex(charset[symbol_index + shift + Ms : symbol_index + 2 * Ms + shift]),
                                       binary_to_hex(charset[symbol_index + shift - Ms : symbol_index + shift]))
                    '''

                '''
                print(binary_to_hex(symbol_temp), binary_to_hex(buffer[(search_index + shift) % len(buffer) : \
                                       (search_index + shift) % len(buffer) + Ms]))
                '''

                if len(more_symbols_temp) >= len(more_symbols):
                    more_symbols = more_symbols_temp
                    counter = counter_temp
                    repeat_index = repeat_index_temp

                    #print(binary_to_hex(more_symbols), counter)

        
        symbol_index += counter * Ms + Ms

        symbol_result = charset[symbol_index - Ms : symbol_index]


        if is_testing:
            result += f'({repeat_index // 8}, {counter}, {binary_to_hex(symbol_result) if len(symbol_result) > 7 else symbol_result})'
        else:
            repeat_index_bits = hex_to_binary((repeat_index // Ms).to_bytes(Ms // 8))
            counter_bits = hex_to_binary(counter.to_bytes(Ms // 8))
            result += f'{repeat_index_bits}{counter_bits}{symbol_result}'
    
    return result


def LZ77_decoding(charset: str, buff_size: int, Ms: int):

    
    result = ''

    for triplet in range(0, len(charset), Ms * 3):
        
        offset = int(charset[triplet : triplet + Ms], 2) * Ms
        length = int(charset[triplet + Ms : triplet + 2 * Ms], 2)
        symbol = charset[triplet + 2 * Ms : triplet + 3 * Ms]

        symbol_index = 0

        border = len(result)

        #print(offset, length, binary_to_hex(symbol))
        
        for shift in range(0, length * 8, Ms):
            result += result[border - offset + shift % border : border - offset + Ms + shift % border]
        
        result += symbol

        #print(binary_to_hex(result))

    return result