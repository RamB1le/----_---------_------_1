import methods
import numpy as np

def main():

    x = np.arange(1, 5, 1)
    print(x)
    y = 1
    print(f(y))



    print(f(x))

def f(x):
    return 2 * x


if __name__ == '__main__':
    main()