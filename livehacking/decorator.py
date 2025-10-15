import functools

# def mach_eine_funktion_die_immer_fix_was_ausgibt(msg):
#     def ausgib():
#         print(msg)
#     return ausgib

# blah = mach_eine_funktion_die_immer_fix_was_ausgibt('blah')
# blah()
# hallo = mach_eine_funktion_die_immer_fix_was_ausgibt('hallo')
# hallo()

def debug(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f'DEBUG: {func.__name__} aufgerufen mit args={args}, kwargs={kwargs}')
        return func(*args, **kwargs)
    return wrapper

@debug
def eine_funktion(a, b, c):
    print(f'eine_funktion: {a}, {b}, {c}')
    return sum(a,b,c)

@debug
def noch_eine_funktion(d, e):
    print(f'noch_eine_funktion: {d}, {e}')


s =  eine_funktion(1,2,3)
print(s)
# noch_eine_funktion(4, 5)

print(eine_funktion.__name__)
