from .supplements import *

def LZSS_encoding(charset: str, buff_size: int, pref_size: int, Ms: int, is_testing = False):

    
    result = ''
    buffer = '`' * buff_size
    symbol_index = 0

    while symbol_index < len(charset):

        search_index_result = -1
        len_symbols_result = 1

        pref = charset[symbol_index : symbol_index + pref_size]

        #print(binary_to_hex(pref))

        for len_symbols in range(1, len(pref) // Ms):

            symbols = pref[:len_symbols * Ms]
            
            #print(symbols, symbols in buffer)

            for search_index in range(0, buff_size - len(symbols), Ms):

                if buffer[search_index : search_index + len(symbols)] == symbols:

                    len_symbols_result = len_symbols
                    search_index_result = search_index

                    break

        symbol_index += len_symbols_result * Ms

        buffer += pref[:len_symbols_result * Ms]
        buffer = buffer[-buff_size:]

        #print(buffer, symbol_index)

        if search_index_result == -1:

            result += '0' + pref[0 : Ms]

            #print(binary_to_hex(pref[0 : Ms]))

        else:

            result += '1' + hex_to_binary(search_index_result.to_bytes(Ms // 8)) + \
                            hex_to_binary(len_symbols_result.to_bytes(Ms // 8))
            #print(search_index_result // 8, len_symbols_result)
        
    return result