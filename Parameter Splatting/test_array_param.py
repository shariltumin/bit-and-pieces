
def foo(p,q,c,buf=bytearray(10)): # create "private" buf once only
    print(buf[p])
    buf[q]=ord(c)
    return chr(buf[p])

w = foo(6,5,'X') # without buf in argument - use private buf
assert 'X' == foo(5,4,'Y')
assert 'Y' == foo(4,3,'Z')

buf5=bytearray(5)
w = foo(1,2,'x',buf5) # use buf5 instead of private buf
assert 'x' == foo(2,3,'y',buf5)
assert 'y' == foo(3,4,'z',buf5)
print(buf5)

# Now use the "Mutable Default" private buf 
assert 'Z' == foo(3,2,'a')

