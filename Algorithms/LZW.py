from .supplements import *

def LZW_encoding(charset: str, buff_size: int, Ms: int, alphabet: list):

    
    result = ''
    buffer = {}
    symbol_index = 0
    last_code = 0

    try:
        binary_to_hex(alphabet[0])

        for alphabet_symbol in alphabet:
            buffer[alphabet_symbol] = last_code
            last_code += 1

    except Exception as e:

        for alphabet_symbol in alphabet:
            buffer[hex_to_binary(alphabet_symbol)] = last_code
            last_code += 1

    #print(buffer)

    while symbol_index < len(charset):

        shift = 0
        
        symbol = charset[symbol_index : symbol_index + Ms]
        more_symbols = symbol

        if symbol in buffer.keys():

            while more_symbols in buffer.keys() and symbol_index + shift < len(charset):
                shift += Ms

                symbol = charset[symbol_index + shift : symbol_index + Ms + shift]
                more_symbols += symbol

        #print(symbol_index)

        #print(symbol)
        #print(symbol_index, len(charset), binary_to_hex(more_symbols), end='')
        #print(buffer[more_symbols[:-Ms]])

        if len(more_symbols[:-Ms]) == 0:

            buffer_index = hex_to_binary(buffer[more_symbols].to_bytes(Ms // 8)) if more_symbols in buffer.keys() else '0' * Ms
            result += f'{buffer_index}'
            break

        else:
            symbol_index += len(more_symbols[:-Ms])

        if more_symbols not in buffer.keys() and len(buffer.keys()) < buff_size:
            buffer[more_symbols] = last_code
            last_code += 1
        
        buffer_index = hex_to_binary(buffer[more_symbols[:-Ms]].to_bytes(Ms // 8)) if more_symbols[:-Ms] in buffer.keys() else '0' * Ms
        result += f'{buffer_index}'
    
    return result


def LZW_decoding(charset: str, buff_size: int, Ms: int, alphabet: list):
    
    result = ''
    buffer = {}
    symbol_index = 0
    last_code = 0
    old_buffer_index = -1

    try:
        binary_to_hex(alphabet[0])

        for alphabet_symbol in alphabet:
            buffer[hex_to_binary(last_code.to_bytes(Ms // 8))] = alphabet_symbol
            last_code += 1

    except Exception as e:

        for alphabet_symbol in alphabet:
            buffer[hex_to_binary(last_code.to_bytes(Ms // 8))] = hex_to_binary(alphabet_symbol)
            last_code += 1

    while symbol_index < len(charset):
    
        buffer_index = charset[symbol_index : symbol_index + Ms]

        try:
            if old_buffer_index != -1:
                buffer[hex_to_binary(last_code.to_bytes(Ms // 8))] = buffer[old_buffer_index] + \
                                                                    buffer[buffer_index][:Ms]
        except KeyError:
            if old_buffer_index != -1:
                buffer[hex_to_binary(last_code.to_bytes(Ms // 8))] = buffer[old_buffer_index] + \
                                                                    buffer[old_buffer_index][:Ms]

        result += buffer[buffer_index]

        if old_buffer_index != -1:
            #print(binary_to_hex(result), last_code, 
            #    binary_to_hex(buffer[hex_to_binary(last_code.to_bytes(Ms // 8))]), hex_to_binary(last_code.to_bytes(Ms // 8)))
            
            last_code += 1

        #print(hex_to_binary(last_code.to_bytes(Ms // 8)))

        old_buffer_index = buffer_index
        symbol_index += Ms
    
    return result