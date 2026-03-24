from supplements import *

def RLE_encoding(charset, Ms=8, Mc=8):

    output = ''
    symbol_index = Ms

    while symbol_index < len(charset):

        if (charset[symbol_index - Ms : symbol_index] == \
           charset[symbol_index : symbol_index + Ms]):
            
            counter = 1

            while (charset[symbol_index - Ms : symbol_index] == \
                  charset[symbol_index : symbol_index + Ms]):

                while (charset[symbol_index - Ms : symbol_index] == \
                  charset[symbol_index : symbol_index + Ms]) and counter < 127:
                    
                    counter += 1
                    symbol_index += Ms

                output += meta_data_maker(True, counter, Mc) + charset[symbol_index - Ms : symbol_index]

                counter = 0

                #print(meta_data_maker(True, counter, Mc), charset[symbol_index - Ms : symbol_index])

            symbol_index += Ms
        
        else:
            while (charset[symbol_index - Ms : symbol_index] != \
                  charset[symbol_index : symbol_index + Ms]):
                
                output_temp_shtuka = ''
                counter = 0

                while (charset[symbol_index - Ms : symbol_index] != \
                  charset[symbol_index : symbol_index + Ms]) and counter < 127:
                    
                    output_temp_shtuka += charset[symbol_index - Ms : symbol_index]
                    counter += 1
                    symbol_index += Ms

                output += meta_data_maker(False, counter, Mc) + output_temp_shtuka

                #print(meta_data_maker(False, counter, Mc), output_temp_shtuka)
      
    
    output = hex_to_binary(Ms.to_bytes(1)) + hex_to_binary(Mc.to_bytes(1)) + output
    
    return output


def RLE_decoding(charset):
    Ms = charset[0]
    Mc = charset[1]

    symbol_index = 2

    output = bytearray()

    while symbol_index < len(charset):

        ruling_thing = charset[symbol_index : symbol_index + Mc]
        is_repeat = True if int.from_bytes(ruling_thing) > 127 else False
        counter = int.from_bytes(ruling_thing) - 128 * is_repeat

        symbol_index += Mc

        symbol = charset[symbol_index : symbol_index + Ms]

        symbol_index += Ms

        print(counter, symbol)

        if is_repeat:
            for i in range(counter):
                output += bytearray(symbol)
        
        else:
            for i in range(counter):

                output += bytearray(charset[symbol_index : symbol_index + Mc])

    return output