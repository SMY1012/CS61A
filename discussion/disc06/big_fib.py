def gen_fib():
    n ,add = 0 ,1
    while True:
        yield n
        n ,add = n + add, n
lambda t :[ next(t) for _ in range(10)] (gen_fib())
def fib():
    n ,add = 0,1
    while True :
        yield n 
        n ,add = n + add ,n
next(filter(lambda n :n > 2024, gen_fib))