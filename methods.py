class Bisection:
    def __init__(self, f, max_iter, error, a, b, partition_number):
        self.func = f
        self.max_iter = max_iter
        self.error = error
        self.left = a
        self.right = b
        self.partition_number = partition_number

        #self.info = {'variables': [], 'values': [], 'errors': [], 'iteration': [], 'segment': []}
        self.info = []

    # Проверяет знаки на концах функции, а также на близость к решению(нужно переименовать метод по-хорошему)
    def is_valid_function(self):
        expr1 = (self.func(self.left) < 0 and self.func(self.right) > 0)
        expr2 = (self.func(self.left) > 0 and self.func(self.right) < 0)

        return expr1 or expr2 or abs(self.func(self.left)) < self.error or abs(self.func(self.right)) < self.error


    def criterion(self, l, r):
        return r - l

    # Делаем разбиение отрезка на подотрезки, возвращает точки
    def partition(self):
        length = (self.right - self.left) / self.partition_number

        points = []
        for x in range(self.left, self.right, length):
            points.append(x)

        return points

    # Решает задачу поиска нулей функции
    def solve(self):

        partition_points = self.partition()

        func_has_nulls = False
        
        for i in range(len(partition_points) - 1):

            p_cur = partition_points[i]
            p_next = partition_points[i + 1]

            l = p_cur
            r = p_next

            if not self.is_valid_function():
                continue

            func_has_nulls = True 
            d = {'variables': [], 'values': [], 'errors': [], 'iteration': [], 'segment': []}

            for k in range(self.max_iter):

                c = (l + r) / 2

                d['variables'].append(c)
                d['values'].append(self.func(c))
                d['errors'].append(r - l)
                d['iteration'].append(k)
                d['segment'].append((l, r))


                if abs(self.func(c)) < self.error:
                    break

                if self.sign_f(c) != self.sign_f(l):
                    r = c
                elif self.sign_f(c) != self.sign_f(r):
                    l = c

            self.info.append(d)  # НЕОБХОДИМО РЕАЛИЗОВАТЬ ПРОВЕРКУ НА ПОВТОР КОРНЕЙ, ЭТО МОЖЕТ БЫТЬ НА ГРАНИЦЕ ОТРЕЗКА!!!

        if func_has_nulls == False:
            raise AttributeError('На заданном отрезке функция не имеет корней! Поробуйте увеличить разбиение!')    
        
    # Знак функции в точке x 
    def sign_f(self, x):
        if self.func(x) > 0:
            return 1
        elif self.func(x) < 0:
            return 0

class Newton:
    def __init__(self):
        pass



    def criterion():
        pass

    def grad():
        pass

    def solve():
        pass