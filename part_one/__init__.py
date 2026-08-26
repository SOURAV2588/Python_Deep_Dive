def outer_func():
    x = 'hello world'
    def inner_func():
        nonlocal x
        x = 'hello from inner function'
    inner_func()
    print(x)

outer_func()