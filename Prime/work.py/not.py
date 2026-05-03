import webbrowser
# 🔹 🔥 Задание 5 (посложнее — всё вместе)

# Напиши программу, которая:

# Просит пользователя ввести текст

# Если текст пустой (not text), вывести:

# Вы ничего не ввели

# Если пользователь вводит слово "стоп" — программа заканчивается (break)

# Во всех остальных случаях:

# Замени в тексте слово "плохо" на "хорошо"

# Если в тексте есть цифры — пропусти этот ввод (continue)

# Иначе выведи изменённый текст


# 1)

# num = int(input("enter num:"))

# if not num > 0:
#     print("Число не положительное")
# else:
#     print("Число положительное")

# # 2) 

# numbers = [1, 5, -3, 7, -2, 8, -1]
# for i in numbers:
#     if i < 0:
#         continue
#     else:
#         print(i)


# # 3) 

# while True:
#     num = int(input("enter num:"))
#     if num == 0:
#         print("Программа завершена")
#         break
#     print(num)

# # 4) 

# text = "Я люблю кошек, кошки очень милые"
# text1 = text.replace("кошки","собаки")
# print(text1)


# # 5) 

# text = input("enter text:")

# for i in text:
#     if not text:
#         print("Вы ничего не ввели")
#     elif text == "стоп":
#         break
#     elif  text == "плохо":
#         text = text.replace("плохо","хорошо")
#         print(text)
#     elif i.isdigit():
#         break
#     elif not i.isdigit():
#         print(text)
#     else:
#         text = text.replace(text,"хорошо")
#         print(text)


