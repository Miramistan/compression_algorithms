from supplements import *

def LZ78_encoding(charset: str, buff_size: int, Ms: int, is_testing = False):

    
    result = ''
    buffer = {}
    symbol_index = 0
    last_code = 1

    while symbol_index < len(charset):

        shift = 0
        
        symbol = charset[symbol_index : symbol_index + Ms]
        more_symbols = symbol

        if symbol in buffer.keys():

            while more_symbols in buffer.keys() and symbol_index + shift < len(charset):
                shift += Ms

                symbol = charset[symbol_index + shift : symbol_index + Ms + shift]
                more_symbols += symbol

        #print(symbol_index / Ms)

        symbol_index += len(more_symbols)

        if more_symbols not in buffer.keys() and len(buffer.keys()) < buff_size:
            buffer[more_symbols] = last_code
            last_code += 1
        
        if is_testing:
            result += f'({binary_to_hex(symbol) if len(symbol) > 7 else symbol})'
        else:
            buffer_index = hex_to_binary(buffer[more_symbols[:-Ms]].to_bytes(Ms // 8)) if more_symbols[:-Ms] in buffer.keys() else '0' * Ms
            result += f'{buffer_index}{more_symbols[-Ms:]}'

            #print(buffer_index, more_symbols,  buffer)
    
    return result

def LZ78_decoding(charset: str, buff_size: int, Ms: int):
    
    result = ''
    buffer = {'0' * 8: ''}
    symbol_index = 0
    last_code = 1

    while symbol_index < len(charset):
        
        buffer_index = charset[symbol_index : symbol_index + Ms]
        symbol = charset[symbol_index + Ms : symbol_index + 2 * Ms]

        result += buffer[buffer_index] + symbol

        #print(hex_to_binary(last_code.to_bytes(Ms // 8)))

        buffer[hex_to_binary(last_code.to_bytes(Ms // 8))] = buffer[buffer_index] + symbol
        symbol_index += Ms * 2

        last_code += 1
    
    return result