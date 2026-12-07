#Decorators allow you to define reusable building blocks that can change or extend the behaviour of other functions
#And they let you do that without permanently modifying the wrapped function itself. The function's behaviour changes only
#when it's decorated
import functools


def null_decorator(func):
    return func
#Let's use it to decorate(or wrap) another function:
def greet():
    return 'Hello!'

greet = null_decorator(greet)
print(greet())
#basically, we give greet as an argument(function) for another function - null_decorator

#instead of explicitly calling null_decorator on greet and then reassigning the greet variable you can use Python @ syntax for
#decorating a function more conveniently

@null_decorator
def greet():
    return 'Hello!'
print(greet())

#Putting an @null_decorator line in front of the function definition is the same as defining the function first and then running
#through the decorator

#now, let's write decorator which really modifies behaviour of the function

def uppercase(func):
    def wrapper():
        original_result = func()
        modified_result = original_result.upper()
        return modified_result
    return wrapper

#uppercase decorator defines a new function on the fly(a closure) and uses it to wrap the input function in order to modify
#behaviour at call time
@uppercase
def greet():
    return 'Hello!'
print(greet())
########################################################################################################################
#Now let's apply MULTIPLE decorators to a function:
def strong(func):
    def wrapper():
        return '<strong>' + func() + '<strong>'
    return wrapper

def emphasis(func):
    def wrapper():
        return '<em>' + func() + '<em>'
    return wrapper

#Now, let's take these two decorators and apply them to our greet function at the same time:

@strong
@emphasis
def greet():
    return 'Hello'
print(f'And, what about the combination of decorators: {greet()}')
#This clearly shows in what order the decorators were applied: FROM BOTTOM TO TOP
#that's very similar with construction of the house(from first floor to N-floor)

#and of course decorators can get arguments:
def proxy(func):
    @functools.wraps(func) #it's necessary for giving metadata to the wrapper
    def wrapper(*args,**kwargs):
        return func(*args, **kwargs)
    return wrapper


#so args and kwargs basically OPTIONAL arguments - it means that we are entitled not to give them at all - function won't raise an error in that case
#example of a function with one REQUIRED argument and OPTIONAL arguments:
#STARS ARE USED FOR UNPACKING
def foo(required,*args,**kwargs):
    print(required)
    if args:
        print(f'args: {args}')
    if kwargs:
        print(f'kwargs: {kwargs}')

#if we call a function with additional(optional) arguments than:
#1) args will collect extra positional arguments as a TUPLE because the parameter name has a prefix *
#2) kwargs will collect extra keyword arguments as a dictionary because the parameter name has a **prefix
#as we call the function with various combinations of arguments, you will see how Python collects them inside the args and kwargs parameters
print(foo('cool_code',1,2,3,34,key1='value',key2=999))

#And of course we can use args and kwargs not only in functions, but in wrappers(means decorators)
def trace(f):
    @functools.wraps(f)
    def decorated_function(*args,**kwargs):
        print(f, args, kwargs)
        result = f(*args,**kwargs)
        print(result)
    return decorated_function

@trace
def greet(greeting, name):
    return f'{greeting}, {name}!'
greet('Hello','Bob')
























