with open('text.txt', 'w'):
    pass
print("Введите Фио, Город в которм хотели бы побывать, любимое блюдо, цвет телеофна, название любимой книги")
with open("text.txt", "a",  encoding='utf-8') as file:
    for _ in range(5):
        input_value = input("Введите данные поочередно, в том же порядке как и просилось:")
        file.write(input_value + "\n") 