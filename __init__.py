import atexit

_real_print = print  

def print_footer():
    _real_print("\n--- Saurav Raj | R24CA2CA0028 ---\n")

atexit.register(print_footer)

def print(*args, **kwargs):
    _real_print(*args, **kwargs)