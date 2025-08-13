import numpy as np
import matplotlib.pyplot as plt
from functions import *

S_i = 100  # initial stock price
t = 1  # time to maturity (years)
r = 0.05  # annual risk-free interest rate
sigma = 0.2  # volatility

# Strike price array
x_start = 80
x_end = 120
x_num_points = 10
x_step = (x_end-x_start)/x_num_points
x_list = np.linspace(x_start, x_end, x_num_points)

# Stock price at maturity array
y_start = 80
y_end = 120
y_num_points = 10
y_step = (y_end-y_start)/y_num_points
y_list = np.linspace(y_start, y_end, y_num_points)

X, Y = np.meshgrid(x_list, y_list)
Z_call, Z_put = PnL(S_i, X, t, r, sigma, Y)

extent = (x_list[0] - x_step / 2, x_list[-1] + x_step / 2,
          y_list[0] - y_step / 2, y_list[-1] + y_step / 2)

if __name__ == '__main__':
    plt.figure(figsize=(6, 5))
    im = plt.imshow(Z_call, origin='lower', cmap='RdYlGn', extent=extent, aspect='auto')
    plt.colorbar(im, label='Call PnL')
    plt.xticks(x_list, labels=[f"{val:.1f}" for val in x_list], fontsize=8)
    plt.yticks(y_list, labels=[f"{val:.1f}" for val in y_list], fontsize=8)
    for i in range(y_num_points):
        for j in range(x_num_points):
            plt.text(x_list[j], y_list[i], f"{Z_call[i, j]:.2f}", ha='center', va='center', color='black', fontsize=8)
    plt.xlabel('Strike Price')
    plt.ylabel('Stock Price at Maturity')
    plt.title('Call PnL Heatmap')
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(6, 5))
    im = plt.imshow(Z_put, origin='lower', cmap='RdYlGn', extent=extent, aspect='auto')
    plt.colorbar(im, label='Put Price')
    plt.xticks(x_list, labels=[f"{val:.1f}" for val in x_list], fontsize=8)
    plt.yticks(y_list, labels=[f"{val:.2f}" for val in y_list], fontsize=8)
    for i in range(y_num_points):
        for j in range(x_num_points):
            plt.text(x_list[j], y_list[i], f"{Z_put[i, j]:.2f}", ha='center', va='center', color='black', fontsize=8)
    plt.xlabel('Strike Price')
    plt.ylabel('Stock Price at Maturity')
    plt.title('Put PnL Heatmap')
    plt.tight_layout()
    plt.show()
