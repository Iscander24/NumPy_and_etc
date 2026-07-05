# import numpy as np
# import csv
#
# with open (r"C:\Users\user\Desktop\ДАННЫЕ ПО MOEX\Аэрофлот [Price].txt") as file:
#     reader = csv.reader(file)
#     table = list()
#
#     for row in reader:
#         table.append(row)
#
# securityResults = np.array(table)
# securityClosePricesT = securityResults[2:,7].astype(float)
# securityClosePricesT1 = securityResults[1:-1,7].astype(float)
#
# returns = securityClosePricesT/securityClosePricesT1 - 1
# # log_returns = np.log(securityClosePricesT/securityClosePricesT1)
# stdReturns = np.std(returns)
# meanReturns = np.mean(returns)
# lastPrice = securityClosePricesT[-1]
# simulations = int(input("Количество симуляций (целое число): "))
# days = int(input("Горизонт планирования (торговых дней): "))
# MDD = float(input("Максимально допустимая просадка: "))
# profit_percent = float(input("Желаемая доходность: "))
# MDD_calc = 1 - MDD/100
# profit_percent_calc = profit_percent/100 + 1
#
# rng = np.random.default_rng(42)  #????
#
# return_matrix_sim = rng.normal(loc=meanReturns, scale=stdReturns, size=(simulations,days))
# prices = lastPrice * np.cumprod(1 + return_matrix_sim, axis=1)
# # prices = lastPrice * np.exp(np.cumsum(log_return_matrix_sim, axis=1))
# final_prices = prices[:, -1]
#
#
# print(f""" Среднее: {final_prices.mean()}
#            Диапазон: от {final_prices.min()} до {final_prices.max()}
#            Вероятность дохода: {(final_prices > lastPrice).mean().astype(float) *  100} %
#            Вероятность желаемого дохода {profit_percent}%: {(final_prices > lastPrice * profit_percent_calc).mean().astype(float) * 100}%
#            Вероятность убытка в размере {MDD}%: {(final_prices < lastPrice * MDD_calc).mean().astype(float) * 100}%""")
#
#
#
