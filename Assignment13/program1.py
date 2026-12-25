def Area(No1,No2):
    
    return No1*No2


def main():

    lenth = int(input("Enter lenth"))
    Breadth = int(input("Enter Breath"))

    Result = Area(lenth,Breadth)

    print("Area of rectangle is:",Result)

if __name__=="__main__":
    main()