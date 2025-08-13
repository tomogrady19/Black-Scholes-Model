import numpy as np
from scipy.stats import norm


def black_scholes_model(S, K, t, r, sigma):
    """
    Calculates the price of European call/put option using the Black-Scholes formula.

    Parameters:
    S: Stock price
    K: Strike price of the option
    t: Time to maturity (years)
    r: Risk-free interest rate (annual)
    sigma: Volatility of the underlying asset (standard deviation, annual)
    """
    sqrt_t = np.sqrt(t)
    exp_rt = np.exp(-r*t) #discount factor for present value of strike price

    # normalized measure of how far S is from K, accounting for interest and volatility
    d1 = (np.log(S/K) + (r + sigma**2/2)*t) / (sigma*sqrt_t)
    # adjusted for volatility (removes the drift term)
    d2 = d1 - sigma*sqrt_t

    #Expected gain from buying the stock minus discounted cost of exercising the option
    call_premium = S*norm.cdf(d1) - K*exp_rt*norm.cdf(d2)
    # Discounted expected gain from selling the stock minus cost of buying it at market price
    put_premium = K*exp_rt*norm.cdf(-d2) - S*norm.cdf(-d1)
    return call_premium, put_premium


def PnL(S_i, K, t, r, sigma, S_f):
    """
    Calculates the PnL for the buyer of a call/put option.

    Parameters:
    S_i: Initial stock price (when option was bought)
    K: Strike price of the option
    t: Time to maturity (years)
    r: Risk-free interest rate (annual)
    sigma: Volatility of the underlying asset (standard deviation, annual)
    S_f: Stock price at maturity
    """

    call_premium, put_premium = black_scholes_model(S_i, K, t, r, sigma)

    # Calculate PnL, considering that option won't be exercised if it would make a loss.
    call_PnL = np.maximum(S_f - K, 0) - call_premium
    put_PnL = np.maximum(K - S_f, 0) - put_premium

    return call_PnL, put_PnL



