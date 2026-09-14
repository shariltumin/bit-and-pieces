
t_cnt = 0
p_cnt = 0

ver = {
 "#1": 9,
 "#2": 12,
 "#3": 15,
 "#4": 20,
 "#5": 12,
 "#6": 25,
 "#7": 20,
 "#8": 14,
}

msg = {
 "#1": "use default values",
 "#2": "use b and c default values, set a at call time",
 "#3": "use c default value, set a and b at call time",
 "#4": "use args splat",
 "#5": "use args splat and defaults values",
 "#6": "use args splat and kwargs double-splat",
 "#7": "use kwargs double-splat and default values",
 "#8": "use kwargs double-splat only and default values",
}

def test(a=1, b=2, c=3):
    return (a+b)*c

my_func = test

#1 use default values
t_cnt += 1
try:
   assert ver["#1"] == test()
   print(f"[PASS] #1 - {msg['#1']}")
   p_cnt +=1
except AssertionError:
   print(f"[FAIL] #1 - {msg['#1']}")

#2 use b and c default values, set a at call time
t_cnt += 1
try:
   assert ver["#2"] == test(2) 
   print(f"[PASS] #2 - {msg['#2']}")
   p_cnt +=1
except AssertionError:
   print(f"[FAIL] #2 - {msg['#2']}")

#3 use c default value, set a and b at call time
t_cnt += 1
try:
   assert ver["#3"] == test(2,3) 
   print(f"[PASS] #3 - {msg['#3']}")
   p_cnt +=1
except AssertionError:
   print(f"[FAIL] #3 - {msg['#3']}")

#4 use args splat
t_cnt += 1
arg = (2,3,4)
try:
   assert ver["#4"] == test(*arg)
   print(f"[PASS] #4 - {msg['#4']}")
   p_cnt +=1
except AssertionError:
   print(f"[FAIL] #4 - {msg['#4']}")

#5 use args splat and defaults values
t_cnt += 1
arg = (2,)
try:
   assert ver["#5"] == test(*arg)
   print(f"[PASS] #5 - {msg['#5']}")
   p_cnt +=1
except AssertionError:
   print(f"[FAIL] #5 - {msg['#5']}")

#6 use args and kwargs splats
t_cnt += 1
arg = (2,)
kwargs = {'c':5, 'b':3}
try:
   assert ver["#6"] == my_func(*arg, **kwargs)
   print(f"[PASS] #6 - {msg['#6']}")
   p_cnt +=1
except AssertionError:
   print(f"[FAIL] #6 - {msg['#6']}")

#7 use kwargs splat and default values
t_cnt += 1
arg = ()
kwargs = {'a':2, 'c':5}
try:
   assert ver["#7"] == test(*arg, **kwargs)
   print(f"[PASS] #7 - {msg['#7']}")
   p_cnt +=1
except AssertionError:
   print(f"[FAIL] #7 - {msg['#7']}")

#8 use kwargs splat only and default values
t_cnt += 1
kwargs = {'c':2, 'a':5}
try:
   assert ver["#8"] == test(**kwargs)
   print(f"[PASS] #8 - {msg['#8']}")
   p_cnt +=1
except AssertionError:
   print(f"[FAIL] #8 - {msg['#8']}")

if t_cnt == p_cnt:
   print(f"\nAll {t_cnt} tests completed successfully.")
else:
   print(f"\n{p_cnt} tests passed, {t_cnt-p_cnt} fail.")

