while True:
    print("1.+")
    print("2.-")
    print("3.*")
    print("4./")
    print("5.**")
    print("6.%")
    print("7.Exit")
    choice=input("Enter a Number 1-2-3-4-5-6-7 : ")
    if choice=="7":
        print("Exit")
        break
    if choice not in ("1","2","3","4","5","6"):
        print("Entekhab Shoma Na Motabar Asst.")
        break
    num1=float(input("Enter a Number1 : "))
    num2=float(input("Enter a Number2 : "))
    if choice =="1":
        result=num1+num2
        print("Natije Jame : ",(result))
    elif choice =="2":
        result=num1-num2
        print("Natije Tafrigh : ",(result))
    elif choice =="3":
        result=num1*num2
        print("Natije Zarb : ",(result))
    elif choice =="4":
        if num2 !=0:
            result=num1/num2
            print("Natije Taghsim : ",(result))
        else:
            print("Error! Taghsim Bar Sefr Emkan Pazir Nist.")
    elif choice =="5":
        result=num1**num2
        print("Natijeh Tawan : ",(result))
    elif choice =="6":
        if num2 !=0:
            result=num1%num2
            print("Natijeh Baghimandeh Taghsim : ",result)
        else:
            print("Error! Taghsim Bar Sefr Emkan Pazir Nist.")
