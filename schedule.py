def schedule(jugyo, month, day):
    one = []
    for i in range(4):
        one.append(0)

    j = 1
    for i in range(14):
        i += 1
        print("x")
        while j <= 6:
            one.append(1)
            if i == 4 and j == 1:
                one.append(0)
            else:
                one.append(i)
                j += 1



    print(one)

schedule(12, 4, 10)
