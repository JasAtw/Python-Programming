while True:
    try:
        n = int(input("Pick a number: "))
        if n > 0:
            break
        else:
            print("Please enter a positive integer")
    except ValueError:
        print("Please enter a positive integer")

i = 0
while i**2<=n:
    if i % 2 == 0:
        answer = i**2
        print(answer)
    i = i + 1
