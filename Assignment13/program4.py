def Binary(No):

    Result = ""

    if No == 0:
        return "0"

    while No > 0:
        Rem = No % 2
        Result = str(Rem) + Result
        No = No // 2

    return Result


def main():

    num = int(input("Enter Number: "))

    Result = Binary(num)

    print("Binary Equivalent:", Result)


if __name__ == "__main__":
    main()