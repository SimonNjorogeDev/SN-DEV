# Generator ae functions that can pause and resume their execution. It returns a genrator object, whic is an iterator when called.
# Generators allows you to iterate over data without storing the entire dataset in memory
# It uses yield keyword instead of return
# The yield keyword is what makes a function a generator. When yield is encountere, the function's state is saved and value is returned. The next time the generator is called, it continues from where it left
def count_up_to(n):
    count = 1
    while count <= n:
        yield count
        count += 1

for num in count_up_to(10):
    print(num)

# Generators are memory efficient because they generate values on the fly instead of sorting everything in memory especially for large datasets.