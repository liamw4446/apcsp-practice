a = 48
b = 18

x = a
y = b
repetitions = 0
while b != 0:
    remainder = a % b
    a = b
    b = remainder
    repetitions = repetitions + 1
print("GCD:", a)
print("Repetitions:", repetitions)

sub_repetitions = 0
if y != 0:
    while x != y:
        if x > y:
            x = x - y
        else:
            y = y - x
        sub_repetitions = sub_repetitions + 1
print("Subtraction GCD:", x)
print("Subtraction repetitions:", sub_repetitions)
