def Circle(R):

    Result = 3.14 * R * R

    return Result


def main():

    radius = float(input("Enter Radius: "))

    Result = Circle(radius)

    print("Area of Circle:", Result)


if __name__ == "__main__":
    main()