import methods
import numpy as np
import function

def main():

    #f = function.ParametricFunction(0, 0, 0.5, 2)

    #mu = np.linspace(f.mu_interval[0], f.mu_interval[1], 10)

    w = 0
    #mu = [0]

    f = function.ParametricFunction(lambda x, p, q, mu, **_: ((x - p)**2 - (mu - q)), 
                                      intervals = {'x': lambda p, s, **_: (p - 3 * s, p + 3 * s), 
                                                   'mu': lambda q, s, **_: (q - s**2, q + 4 * s**2)}, 
                                      params = {'p': 0, 'q': 0, 's': 0.5})

    mu = np.linspace(f.intervals['mu'][0], f.intervals['mu'][1], 10)
    for i in mu:
        b = methods.Bisection(f, i, 100, 10**(-10), 40)
        b.solve()
        if w > 200:
            break
        for q in b.info:
            print(q['variables'][-1], q['values'][-1], q['iteration'][-1], f'mu: {i}')

        w += 1


    

    



if __name__ == '__main__':
    main()