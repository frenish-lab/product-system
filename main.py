from data import login_data 
from admin import adminPanel #admin login
from dealer import dealerPanel #dealer login
from user import userPanel #user login

while True: #login panel
    print("-------login-------")
    print("\n1.admin login")
    print("2.user login")
    print("3.dealer")
    print("4.exit")

    ch=input("enter choice:")

    if ch=="1":

        email=input("enter email:")
        password=input("enter password:")

        for user in login_data:
            if user["email"]==email and user["password"]==password and user["role"]=="admin":
                print("login successful")
                adminPanel()#here is admin file is imported so it give admin panels
                break
        else:
            print("incorrect email or password")

    elif ch=="2":
        userPanel()#user panel shows here like product and all

    elif ch=="3":
        dealerPanel() #dealer panel is showed
    elif ch=="4":
        break    