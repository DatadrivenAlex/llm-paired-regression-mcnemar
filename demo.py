from lab import *

a = dict.fromkeys('abcdef', False)
b = dict.fromkeys('abcdef', True)
r = compare(a, b)
print(f'{r.improvements} improvements; delta={float(r.delta):.2f}; exact p={float(r.p_value):.5f}')
