from function import ParametricFunction

class Bisection:
    def __init__(self, f: ParametricFunction, param_mu: float,  max_iter: int, error: float, partition_number: int):

        

        self.func = f
        self.mu = param_mu
        self.max_iter = max_iter
        self.error = error
        self.left = f.intervals['x'][0]
        self.right = f.intervals['x'][1]
        self.partition_number = partition_number

        self.info = []

    # Проверяет знаки на концах функции
    def is_valid_function(self, l, r):
        expr1 = (self.func(x=l, mu=self.mu) < 0 and self.func(x=r, mu=self.mu) > 0)
        expr2 = (self.func(x=l, mu=self.mu) > 0 and self.func(x=r, mu=self.mu) < 0)

        return expr1 or expr2 


    def criterion(self, l, r):
        return r - l

    # Делаем разбиение отрезка на подотрезки, возвращает точки
    def partition(self):
        length = (self.right - self.left) / self.partition_number

        points = []
        i = 0
        while i < self.partition_number:
            point = self.left + i * length
            points.append(point)
            i += 1

        return points

    # Проверка на наличие повтора корня
    def is_duplicate(self, c):
        for j in range(len(self.info)):
            if abs(self.info[j]['variables'][-1] - c) < 10**(-10):
                return True
        return False

    # Решает задачу поиска нулей функции
    def solve(self):

        # Точки разбиения
        partition_points = self.partition()

        func_has_nulls = False

        #Цикл по участкам разбиения
        for i in range(len(partition_points) - 1):

            p_cur = partition_points[i]
            p_next = partition_points[i + 1]

            l = p_cur
            r = p_next

            # если одинаковый знак на границах, тогда пропускаем
            if not self.is_valid_function(l, r):
                continue

            func_has_nulls = True 
            d = {'variables': [], 'values': [], 'errors': [], 'iteration': [], 'segment': []}


            #Проверка на наличие корней на границе отрезка разбиения
            if abs(self.func(x=l, mu=self.mu)) < self.error or abs(self.func(x=r, mu=self.mu)) < self.error:

                lr_arr = [l, r]
                c = []
                for val in lr_arr:
                    if abs(self.func(x=val, mu=self.mu)) < self.error:
                        c.append(val) 

                for root in c:
                    if not self.is_duplicate(root):
                        d['variables'].append(root) 
                        d['values'].append(self.func(x=root, mu=self.mu))
                        d['errors'].append(r - l)
                        d['iteration'].append(1)
                        d['segment'].append((l, r))
                        self.info.append(d)

                continue

            # Метод бисекции на участке разбиения
            for k in range(self.max_iter):

                c = (l + r) / 2


                d['variables'].append(c)
                d['values'].append(self.func(x=c, mu=self.mu))
                d['errors'].append(r - l)
                d['iteration'].append(k + 1)
                d['segment'].append((l, r))


                if self.criterion(l, r) < self.error:
                    break 

                if abs(self.func(x=c, mu=self.mu)) < self.error:
                   break

                if self.sign_f(c) != self.sign_f(l):
                    r = c
                elif self.sign_f(c) != self.sign_f(r):
                    l = c


            self.info.append(d)

        if func_has_nulls == False:
            #raise AttributeError('На заданном отрезке функция не имеет корней! Поробуйте увеличить разбиение!')    
            print(f'Для mu = {self.mu} корней на заданном отрезке нет.')
        
    # Знак функции в точке x 
    def sign_f(self, x):
        if self.func(x=x, mu=self.mu) > 0:
            return 1
        elif self.func(x=x, mu=self.mu) < 0:  
            return 0

class Newton:
    def __init__(self, f: ParametricFunction,  max_iter: int, error: float,  param_mu=None):

        self.func = f
        self.error = error
        self.max_iter = max_iter
        self.mu = param_mu



    def criterion():
        pass

    def grad():
        pass

    def solve():
        pass