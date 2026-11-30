n = 9875

passes = 0
while n >= 10:
    digit_sum = 0
    while n > 0:
        digit_sum = digit_sum + n % 10
        n = n // 10
    n = digit_sum
    passes = passes + 1
    print("After pass", passes, ":", n)

print("Final digit:", n)
print("Passes:", passes)
