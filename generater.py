def generater_1():
    yield 1
    yield 2

def generater_2():
    yield 3
    yield from generater_1()
    yield 4



print(list(generater_2()))
