import numpy as np
from scipy.stats import norm

def calculate_d1_d2(S, K, T, r, sigma):
    """
    Calculate the d1 and d2 parameters used in the Black-Scholes formula.

    Parameters:
    S : float : Current stock price
    K : float : Strike price of the option
    T : float : Time to expiration in years
    r : float : Risk-free interest rate (annualized)
    sigma : float : Volatility of the underlying stock (annualized)

    Returns:
    d1 : float
    d2 : float
    """
    d1= (np.log(S/K)+(r+(sigma**2*0.5)*T))/(sigma*np.sqrt(T))
    d2 = d1- sigma*np.sqrt(T)
    return d1, d2

def black_scholes_price(S,K,T,r,sigma, option_type='call'):
    """
    Calculate the Black-Scholes price for European call.
    """
    d1,d2= calculate_d1_d2(S,K,T,r,sigma)
    if option_type == 'call':
        price = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    
    elif option_type == 'put':
        price = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)
    else:
        raise ValueError("option_type must be 'call' or 'put'")
    return price

if __name__ == "__main__":
    # Example usage
    S = 100  # Current stock price
    K = 100  # Strike price
    T = 1    # Time to expiration in years
    r = 0.05 # Risk-free interest rate
    sigma = 0.2 # Volatility

    call_price = black_scholes_price(S, K, T, r, sigma, option_type='call')
    put_price = black_scholes_price(S, K, T, r, sigma, option_type='put')

    print(f"Prix de l'action : {S}")
    print(f"Call Option Price: {call_price:.2f}")
    print(f"Put Option Price: {put_price:.2f}")
    