import numpy as np 





class ParametricFunction:
    def __init__(self, func, **kwargs):

        self.function = func 
        self.params = kwargs.get('params')
        self.intervals = None
        #print(self.params)
        intervals = kwargs.get('intervals')
        if intervals is not None:
            self.intervals = {}
            for key in intervals.keys():
                if callable(intervals[key]):
                    self.intervals[key] = intervals[key](**self.params)
                else:
                    self.intervals[key] = intervals[key] 


    def __call__(self, **kwargs):
        if self.params is not None:
            merged_kwargs = kwargs | self.params
        else:
            merged_kwargs = kwargs
        return self.function(**merged_kwargs)

        print(self.intervals)


    