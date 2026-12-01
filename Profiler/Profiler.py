#Profiler
#Analysis Object
#Python 3.11

from inspect import getsource
import timeit, functools
import tracemalloc

class Profiler():

    def __init__(self):
        self.call = ""
        self.source = ""
        self.status = ""
        self.time = 0 
        self.bytes = 0
        self.language = ""

    def profile(self, call, *args) -> None:
        self.call = call.__name__
        self.source = getsource(call)
        self.language = "Python"

        if not args:
            args=[None]
            
        try:
            timer = timeit.Timer(functools.partial(call, args[0]))
            self.time = timer.timeit(1)
            tracemalloc.start()
            call(args[0])
            self.bytes = tracemalloc.get_tracemalloc_memory()
            tracemalloc.stop()
            self.status = "Passed"

        except Exception as e:
            self.status = type(e).__name__ + ': ' + str(e)

        print(vars(self), sep='\n')