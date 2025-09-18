def no_space(x):
    return x.replace(" ", "")

test_1 = "8 j 8   mBliB8g  imjB8B8  jl  B"
test_2 = "8 8 Bi fk8h B 8 BB8B B B  B888 c hl8 BhB fd"
test_3 = "8aaaaa dddd r"    

print("original:", (test_1))
print("Without spaces:", no_space(test_1))

print("\nOriginal:", test_2)
print("Without sapces", no_space(test_2))

print("\nOriginal:", test_3)
print("Without spaces:", no_space(test_3))