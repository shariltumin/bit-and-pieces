With a function, parameters are the blueprints, while arguments are the actual data.

Parameters are the variable names listed in a function's definition. They act as placeholders for the data the function expects to receive.

Arguments are the real values you pass to the function when you call it. 

### Quick Comparison
| Feature | Parameter | Argument |
|---------|-----------|----------|
| What is it? | A placeholder variable | The actual data value |
| Where is it found? | In the function definition | In the function call |
| Alias | Formal Argument | Actual Argument / Actual Parameter |

Code Example (Python style)
```python

# 'x' and 'y' are PARAMETERS (placeholders)
def add_numbers(x, y):
    return x + y

# 5 and 3 are ARGUMENTS (the real data)
result = add_numbers(5, 3) 
```

In the example above, `x` and `y` tell the program: "Expect two pieces of information here." When you run `add_numbers(5, 3)`, the arguments `5` and `3` fill those slots so the math can happen. 

### Parameter splatting

In Python, `def x(*p, **q)` is a function definition that uses two special syntax features: `*` and `**`. 

The `*` and `**` are called splat and double-splat

This definition allows the function `x` to accept a variable number of positional arguments `*p` and a variable number of keyword arguments `**q`.

Let's break down what this means:

-  `*p` (Variable Length Positional Arguments):
   The `*` symbol before p is often referred to as the "splat" operator.
   It allows the function `x` to accept an arbitrary number of positional arguments.
   These positional arguments are collected into a tuple named `p`.

-  `**q` (Variable Length Keyword Arguments):
   The `**` symbol before q is often referred to as the "double-splat" operator.
   It allows the function `x` to accept an arbitrary number of keyword arguments.
   These keyword arguments are collected into a dictionary named `q`.

This feature is useful when we want to pass around functions and arguments using variables in out scripts. See test#6 in the `test.py` script.

```python

def run(f, p, q):
    return f(*p, **q)

w = run(f, (1,), {'c':3, 'b':2})
```

The `x(*p, **q)` syntax unpacks the values of `p` and `q` into the function call, passing the elements of `p` as positional arguments and the key-value pairs of `q` as keyword arguments, which aligns with the function's parameter list.

In Python, default arguments are values assigned to parameters when a function is defined. If you provide an argument for that parameter during the function call, Python uses your value; if you leave it out, Python automatically uses the default value. This makes the parameters optional.

### Key Rules to Keep in Mind
- Order Matters: Required parameters must always come before optional ones.
- The "Mutable Default" Trap: Never use mutable objects like lists `[]` or dictionaries `{}` as default arguments. Python creates the default value only once when the function is defined, not every time it is called. This can cause unexpected behavior across multiple function calls. Use `None` as default for mutable objects is safer.

### Learn by doing

The best way to learn is to try for yourself. Have a look at the test script `test.py` as a start. Understand it, modify it, and soon you will have all under control.

---

Peter commented:
> "Mutable Default Trap" is overly prescriptive. Using a list as a default is a useful technique so long as its behavior is understood.

I agree, and to make things a bit clearer please take a look at `test_array_param.py`.

---

Caveat: To get back RAM from the "private" buffer, you need to delete all the references to the function, which can be tricky. GC can't free the buffer by using the 'gc.collect()' method as long as there is a reference to the function.

```
import sys
from mymod import foo

...
# to free the "private" buffer of foo we need to delete at least these refs
# assuming that 'foo' wasn't "saved" anywhere else.

del foo
del sys.modules['mymod']

```

