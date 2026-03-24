def binary_to_hex(charset: str):
    if len(charset) > 0:
        return int(charset, 2).to_bytes((len(charset) + 7) // 8, 'big')
    else:
        return ''