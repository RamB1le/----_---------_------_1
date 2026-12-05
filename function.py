import numpy as np 



class ParametricFunction: 

    def __init__(self, p, q, s, num_of_function):

        self.p = p
        self.q = q
        self.s = s

        self.num_of_function = num_of_function

        self.x_interval = self.get_x_interval(num_of_function)
        self.mu_interval = self.get_mu_interval(num_of_function)

        self.functions = [lambda x, mu: (x - self.p)**2 - (mu - self.q), 
                          lambda x, mu: (x - self.p)**3 - 3 * self.s**2 * (x - self.p) + mu - self.q, 
                          lambda x, mu: (x - self.p)**4 - 2 * self.s**2 * (x - self.p)**2 + mu - self.q, 
                          lambda x, mu: np.cos((x - self.p) / self.s) - (mu - self.q)]  


    def get_x_interval(self, n):
        match n:
            case 1:
                return (self.p - 3 * self.s, self.p + 3 * self.s)
            case 2:
                return (self.p - 4 * self.s, self.p + 4 * self.s)
            case 3:
                return (self.p - 2 * self.s, self.p + 2 * self.s)
            case 4: 
                return (self.p - 2 * np.pi * self.s, self.p + 2 * np.pi * self.s) 

    def get_mu_interval(self, n):
            match n:
                case 1:
                    return (self.q - self.s**2, self.q + 4 * self.s**2)
                case 2:
                    return (self.q - 2.5 * self.s**3, self.q + 2.5 * self.s**3)
                case 3:
                    return (self.q - 0.5 * self.s**4, self.q + 1.5 * self.s**4)
                case 4: 
                    return (self.p - 2 * np.pi * self.s, self.p + 2 * np.pi * self.s) 

    def __call__(self, x, mu, *args, **kwds):
        return self.functions[self.num_of_function - 1](x, mu) 




    