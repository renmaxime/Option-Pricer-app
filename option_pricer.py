import numpy as np
from scipy.stats import norm


class EuropeanOption:
    def __init__(self, S, K, T, r, sigma, option_type='call'):
        """
        Initialize the European Option parameters.
        """
        self.S= S       # Current stock price
        self.K= K       # Strike price
        self.T= T       # Time to expiration in years
        self.r= r       # Risk-free interest rate (annualized)
        self.sigma= sigma # Volatility of the underlying stock (annualized)
        self.option_type= option_type.lower()

    def _d1_d2(self):
        """
        Calculate the d1 and d2 parameters used in the Black-Scholes formula.
        """
        d1= (np.log(self.S/self.K)+(self.r+(self.sigma**2*0.5)*self.T))/(self.sigma*np.sqrt(self.T))
        d2 = d1- self.sigma*np.sqrt(self.T)
        return d1, d2
    
    def price(self):
        """
        Calculate the Black-Scholes price for the European option.
        """
        d1,d2= self._d1_d2()

        if self.option_type == 'call':
            price = self.S * norm.cdf(d1) - self.K * np.exp(-self.r * self.T) * norm.cdf(d2)
        
        elif self.option_type == 'put':
            price = self.K * np.exp(-self.r * self.T) * norm.cdf(-d2) - self.S * norm.cdf(-d1)

        else:
            raise ValueError("option_type must be 'call' or 'put'")
        return price
    
    def delta(self):
        """
        Calculate the Delta of the European option.
        """
        d1, _= self._d1_d2()
    
        if self.option_type == 'call':
            delta = norm.cdf(d1)
        
        elif self.option_type == 'put':
            delta = norm.cdf(d1) - 1

        else:
            raise ValueError("option_type must be 'call' or 'put'")
        return delta
    
    def gamma(self):
        """
        Calculate the Gamma of the European option.
        """
        d1, _= self._d1_d2()
        gamma = norm.pdf(d1) / (self.S * self.sigma * np.sqrt(self.T))
        return gamma
    
    def vega(self):
        """
        Calculate the Vega of the European option.
        """
        d1, _= self._d1_d2()
        vega = (self.S * norm.pdf(d1) * np.sqrt(self.T))/ 100
        return vega   
    
    def theta(self):
        """
        Calculate the Theta of the European option.
        """
        d1, d2= self._d1_d2()

        if self.option_type == 'call':
            theta = (- (self.S * norm.pdf(d1) * self.sigma) / (2 * np.sqrt(self.T)) 
                     - self.r * self.K * np.exp(-self.r * self.T) * norm.cdf(d2)) 
        
        elif self.option_type == 'put':
            theta = (- (self.S * norm.pdf(d1) * self.sigma) / (2 * np.sqrt(self.T)) 
                     + self.r * self.K * np.exp(-self.r * self.T) * norm.cdf(-d2)) 

        else:
            raise ValueError("option_type must be 'call' or 'put'")
        return theta/365  # Per day 
    

if __name__ == "__main__":
    """Example usage of the EuropeanOption class."""
    my_call = EuropeanOption(S=100, K=100, T=1, r=0.05, sigma=0.2, option_type='call')

    prix = my_call.price()
    
    print(f"Price of the action : {my_call.S}")
    print(f"Price of the call    : {prix:.2f}$")
    print(f"Delta of the call    : {my_call.delta():.4f}")
    print(f"Gamma of the call    : {my_call.gamma():.4f}")
    print(f"Vega of the call     : {my_call.vega():.4f}")
    print(f"Theta of the call    : {my_call.theta():.4f}")







