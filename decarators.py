
# import time

# def timer_dec(base_fn):
#     def enhanced_fn():
#         start_time = time.time()

#         base_fn()

#         end_time = time.time()

#         print(f"Enhanced function - Task time: {end_time - start_time} seconds")

#     return enhanced_fn


# @timer_dec
# def make_tea():
#     print("Brewing tea...")
#     time.sleep(1)
#     print("Tea is ready!")


# @timer_dec
# def make_coffee():
#     print("Making coffee...")
#     time.sleep(1)
#     print("Coffee is ready!")


# make_tea()
# # make_coffee()

class Fibonacci:
    def __init__(self, limit):
        self.limit = limit
        self.a = 0
        self.b = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.a >= self.limit:
            raise StopIteration

        number = self.a
        self.a = self.b
        self.b = number + self.b

        return number


fib = Fibonacci(20)

for num in fib:
    print(num)

    import time
from functools import wraps

def timer(func):

    @wraps(func)
    def wrapper():
        start = time.time()

        result = func()

        end = time.time()

        print("Time taken:", end - start, "seconds")

        return result

    return wrapper


@timer
def add_numbers():
    total = 0

    for i in range(1000000):
        total = total + i

    return total


print("Result:", add_numbers())
print("Function name:", add_numbers.__name__)