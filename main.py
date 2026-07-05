import math
from statistics import median

import numpy as np
import csv

# a = np.array([1,2,3,4])
# print(a.shape)
# print(np.mean(a))
#
# b = a.reshape(2,2)
# print(b.shape)
#
# squares = []
#
# for number in a:
#     squares.append(int(number ** 2))
# print(squares)
#
# def double(x):
#     return x ** 2
#
# double_squares = [double(number) for number in squares if number % 2 == 0]
# print(double_squares)
#
# even = [int (x) for x in filter(lambda x: x% 2==0, a)]
# print(f"{even} + это лямбда")
#
# for i, number in enumerate(double_squares, start = 1):
#     print(f"{i} символ = {number}  это enumerate")
#
# pricesList = np.array([[1,2,3,4,5,6,7,8,9,10],[11,12,13,14,15,16,17,18,19,20]])
# print(pricesList)
# print(pricesList.shape)
#
# # prices = np.array(list(zip((pricesList[0]), pricesList[1])))
# # print(prices)
# arr = np.array([
#     [2, 4, 6],
#     [1, 3, 5]
# ])
# print(arr.mean())

# with open(r"C:\Users\user\Desktop\ДАННЫЕ ПО MOEX\MXI-12.25-3.26 [Price].txt") as file:
# with (open(r"C:\Users\user\Desktop\ДАННЫЕ ПО MOEX\НОВЫЙ.txt", newline="") as file,
#       open(r"C:\Users\user\Desktop\ДАННЫЕ ПО MOEX\НОВЫЙКОПИЯ.txt", "w", newline="") as file2):
#         reader = csv.reader(file)
#         writer = csv.writer(file2)
#
#         writer.writerow(next(reader))
#
#         for row in reader:
#             writer.writerow(row)
# with open (r"C:\Users\user\Desktop\ДАННЫЕ ПО MOEX\MXI-12.25-3.26 [Price].txt") as file:
#     reader = csv.reader(file)
#     table = list()
#
#     for row in reader:
#         table.append(row)
#
# secResults = np.array(table)
# closePrices = secResults[1:,1:].copy().astype(float)  # вся таблица без слов
#
# t = closePrices[1:,6].copy()
# t1 = closePrices[:-1,6].copy()
#
# returns = t / t1 - 1
#
# startprice = closePrices[0,6]
#
# pricesCalc = np.concatenate(([startprice], startprice * np.cumprod(1 + returns)))
# if np.allclose(pricesCalc, closePrices[:,6]):
#     print("success")




# counts, bins = np.histogram( returns, bins=100)
#
# i = np.argmax(counts)
#
# left = bins[i]
# right = bins[i + 1]
#
# values = returns[(returns >= left) & (returns < right)]
#
# print(f"Лучший интервал с {left} по {right}")
# print(values)





# rng = np.random.default_rng()
# mat = rng.random((3,4,3))
# print(mat)
# print (mat[2, :, 1])
#
# print(rng.integers(1,10, (3, 5)))
# print(rng.uniform(1, 20, (3,4)))
#
# print(rng.normal(0, 1, 10))

