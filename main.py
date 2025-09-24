n = int(input())
if n % 2 == 0:
    print("чётное")
else:
    print("нечётное")
if n > 0:
    print("положительное")
elif n < 0:
    print("отрицательное")
else:
    print("ноль")
if 10 <= n <= 50:
    print("принадлежит диапазону [10, 50]")
else:
    print("не принадлежит диапазону [10, 50]")
