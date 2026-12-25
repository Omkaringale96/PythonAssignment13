def Grade(No):

    if No >= 75:
        return "Distinction"

    elif No >= 60:
        return "First Class"

    elif No >= 50:
        return "Second Class"

    else:
        return "Fail"


def main():

    marks = int(input("Enter Marks: "))

    Result = Grade(marks)

    print("Grade:", Result)


if __name__ == "__main__":
    main()