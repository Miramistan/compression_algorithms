def hex_to_binary(charset: bytearray):
    return ''.join(f'{byte:08b}' for byte in charset)