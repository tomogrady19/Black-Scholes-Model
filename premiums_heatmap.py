import numpy as np
import matplotlib.pyplot as plt
from functions import *

K = 100  # strike price
t = 1  # time to maturity
r = 0.05  # annual risk-free interest rate

spot_start = 80
spot_end = 120
spot_num_points = 10
spot_step = (spot_end-spot_start)/spot_num_points
spot_list = np.linspace(spot_start, spot_end, spot_num_points)

vol_start = 0.1
vol_end = 0.3
vol_num_points = 10
vol_step = (vol_end-vol_start)/vol_num_points
vol_list = np.linspace(vol_start, vol_end, vol_num_points)

X, Y = np.meshgrid(spot_list, vol_list)
Z_call, Z_put = black_scholes_model(X, K, t, r, Y)

extent = (spot_list[0] - spot_step / 2, spot_list[-1] + spot_step / 2,
          vol_list[0] - vol_step / 2, vol_list[-1] + vol_step / 2)

if __name__ == '__main__':
    plt.figure(figsize=(6, 5))
    im = plt.imshow(Z_call, origin='lower', cmap='RdYlGn', extent=extent, aspect='auto')
    plt.colorbar(im, label='Call Price')
    plt.xticks(spot_list, labels=[f"{val:.1f}" for val in spot_list], fontsize=8)
    plt.yticks(vol_list, labels=[f"{val:.2f}" for val in vol_list], fontsize=8)
    for i in range(vol_num_points):
        for j in range(spot_num_points):
            plt.text(spot_list[j], vol_list[i], f"{Z_call[i, j]:.2f}", ha='center', va='center', color='black', fontsize=8)
    plt.xlabel('Spot Price')
    plt.ylabel('Volatility')
    plt.title('Call Price Heatmap')
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(6, 5))
    im = plt.imshow(Z_put, origin='lower', cmap='RdYlGn', extent=extent, aspect='auto')
    plt.colorbar(im, label='Put Price')
    plt.xticks(spot_list, labels=[f"{val:.1f}" for val in spot_list], fontsize=8)
    plt.yticks(vol_list, labels=[f"{val:.2f}" for val in vol_list], fontsize=8)
    for i in range(vol_num_points):
        for j in range(spot_num_points):
            plt.text(spot_list[j], vol_list[i], f"{Z_put[i, j]:.2f}", ha='center', va='center', color='black', fontsize=8)
    plt.xlabel('Spot Price')
    plt.ylabel('Volatility')
    plt.title('Put Price Heatmap')
    plt.tight_layout()
    plt.show()
