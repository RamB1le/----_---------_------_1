import methods
import numpy as np
import function

def main():

    f = function.ParametricFunction(0, 0, 0.5, 2)

    mu = np.linspace(f.mu_interval[0], f.mu_interval[1], 10)

    w = 0
    #mu = [0]
    for i in mu:
        b = methods.Bisection(f, i, 100, 10**(-10), 40)
        b.solve()
        if w > 200:
            break
        for q in b.info:
            print(q['variables'][-1], q['values'][-1], q['iteration'][-1], f'mu: {i}')

        w += 1


    #b.solve()

    #for i in b.info:
    #    print(i['variables'][-1], i['iteration'][-1])


    



if __name__ == '__main__':
    main()