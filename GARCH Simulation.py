import numpy as np
import csv
from arch import arch_model
from numba import njit

with open (r"C:\Users\user\Desktop\ДАННЫЕ ПО MOEX\Сбербанк [Price].txt") as file:
    reader = csv.reader(file)
    table = list()

    for row in reader:
        table.append(row)

securityResults = np.array(table)
securityClosePricesT = securityResults[2:,7].astype(float)
securityClosePricesT1 = securityResults[1:-1,7].astype(float)

log_returns = np.log(securityClosePricesT/securityClosePricesT1)

@njit
def garch_sim(simulations, days, mu, omega, alpha, beta, sigma0, r_last, seed=42):

    np.random.seed(seed)

    out = np.zeros((simulations, days))

    for i in range(simulations):

        sigma = sigma0
        r = r_last

        for t in range(days):

            z = np.random.normal()

            sigma = np.sqrt(omega + alpha * r * r + beta * sigma * sigma)
            r = mu + sigma * z

            out[i, t] = r

    return out

garch = arch_model(log_returns * 100,
                   mean = "Constant",
                   vol = "GARCH",
                   p = 1, q = 1,
                   dist = "t")
result = garch.fit(disp="off")

params = result.params

mu = params["mu"] / 100
omega = params["omega"] / 10000
alpha = params["alpha[1]"]
beta = params["beta[1]"]

sigma0 = result.conditional_volatility[-1] / 100
r_last = log_returns[-1]

lastPrice = securityClosePricesT[-1]

simulations = int(input("Количество симуляций (целое число): "))
days = int(input("Горизонт планирования (торговых дней): "))
MDD = float(input("Максимально допустимая просадка: "))
profit_percent = float(input("Желаемая доходность: "))
MDD_calc = 1 - MDD/100
profit_percent_calc = profit_percent/100 + 1

rng = np.random.default_rng(42)  #????

# sim = result.model.simulate(result.params,
#                             nobs=days,
#                             repetitions=simulations)
# log_return_matrix_sim = sim["data"].values.T / 100
log_return_matrix_sim = garch_sim(simulations, days, mu, omega, alpha, beta, sigma0, r_last)

prices = lastPrice * np.exp(np.cumsum(log_return_matrix_sim, axis=1))
final_prices = prices[:, -1]


print(f""" Среднее: {final_prices.mean()}
           Диапазон: от {final_prices.min()} до {final_prices.max()}
           Вероятность дохода: {(final_prices > lastPrice).mean().astype(float) *  100} %
           Вероятность желаемого дохода {profit_percent}%: {(final_prices > lastPrice * profit_percent_calc).mean().astype(float) * 100}%
           Вероятность убытка в размере {MDD}%: {(final_prices < lastPrice * MDD_calc).mean().astype(float) * 100}%""")
print(np.percentile(final_prices, [1, 5, 50, 95, 99]))



