def Perfect(No):

    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    if Sum == No and No > 0:
        return "Perfect Number"
    else:
        return "Not Perfect Number"


def main():

    num = int(input("Enter Number: "))

    Result = Perfect(num)

    print(Result)


if __name__ == "__main__":
    main()