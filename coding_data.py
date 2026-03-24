from PIL import Image
'''
def convert_to_raw(image: Image, file_name, meta_data):
    width = image.width.to_bytes(2)
    height = image.height.to_bytes(2)
    bytes = image.tobytes()
    meta_data = bytearray(meta_data, 'utf-8')

    file_bytes = meta_data + width + height + bytes
    
    with open(file_name, 'wb') as file:
        file.write(file_bytes)

    return file_bytes
'''
with open('assets/enwik9.pmd', 'rb') as file:
    enwik7_data = file.read(10**7)

with open('assets/enwik7.pmd', 'wb') as file:
    file.write(enwik7_data)
'''
with open('assets/warandpeace.txt', 'r') as file:
    russian_text_data = file.read()

with Image.open("assets/Black_and_white.jpg") as image:
    black_white_image = image.convert('1')
    convert_to_raw(black_white_image, 'black_white_image.txt', 'ibw')
black_white_image.save('result_black_white.png')

with Image.open("assets/Shades_of_gray.jpeg") as image:
    grayscale_image = image.convert('L')
    convert_to_raw(grayscale_image, 'grayscale_image.txt', 'igs')
grayscale_image.save('result_grayscale.png')

colorful_image = Image.open("assets/Colorful.jpg")
convert_to_raw(colorful_image, 'colorful_image.txt', 'icf')

with open('assets/r.saver64.exe', "rb") as file:
    content = file.read()
'''