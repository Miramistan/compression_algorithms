from Algorithms import *
import gc

start = 8 * 8
end = 32 * 8
step = 8 * 8

files_to_test = ["black_white_image.txt", "colorful_image.txt",
                 "grayscale_image.txt", "assets/warandpeace.txt", 
                 "assets/enwik9.pmd", "assets/r.saver64.exe"]

for buffer_size in range(start, end, step):

    entropies_dict = {}
    print()
    print(buffer_size)

    for file_test in files_to_test:
        with open("Лаба 1 сем 4/" + file_test, 'rb') as file:
            
            if file_test != "assets/enwik9.pmd":
                data = file.read()
            else:
                data = file.read(10**7)

            file_size = len(data)
            result = len(LZSS_encoding(hex_to_binary(data), buffer_size, buffer_size, 8))


        print(file_test, result, file_size)

        gc.collect()