import json
import re
from data import product_list, cart_list, order_list
from payment import validate_upi_format,luhn_check
def userPanel():

    # load users
    with open("users.json","r") as f:
        login_data = json.load(f)

    while True:

        print("\n1.Register")
        print("2.login")
        print("0.exit")

        u=input("enter your choice:")

        #register
        if u=="1":

            name=input("enter name:")
            email=input("enter email:")

            password=input("enter password:")

            # password validation
            if len(password) < 6:
                print("Password must be at least 6 characters ")
                continue

            if not any(c.isdigit() for c in password):
                print("Password must contain at least 1 number ")
                continue

            if not any(c.isalpha() for c in password):
                print("Password must contain at least 1 letter ")
                continue

            address=input("enter address:")

            phone=input("enter your phone no:")

            # phone validation
            if not phone.isdigit() or len(phone)!=10:
                print("Invalid phone number(must be 10 digits)")
                continue

            phone=int(phone)

            # check duplicate
            exist=False
            for user in login_data:
                if user["email"]==email:
                    exist=True
                    break

            if exist:
                print("Email already registered")
                continue

            new_user={
                "name":name,
                "email":email,
                "password":password,
                "address":address,
                "phone_no":phone,
                "role":"user",
                "orders":0
            }

            login_data.append(new_user)

            # save 
            with open("users.json","w") as f:
                json.dump(login_data,f,indent=4)

            print("Registration successful ")

            continue   # go back to login menu 

        # login
        elif u=="2":

            email=input("enter your email:")
            password=input("enter password:")

            found=False
            current_user=None

            for user in login_data:
                if user["email"]==email and user["password"]==password:
                    print("login successful")
                    found=True
                    current_user=user
                    break

            if found==False:
                print("incorrect email or password ")
                continue

        elif u=="0":
            break


        # only runs after login
        while True:

            print("\n-----products---")

            for i in product_list:
                print(i, product_list[i]["name"], product_list[i]["price"])

            print("6.checkout")
            print("0.exit")

            n=input("enter choice:")

            if n in product_list:

                qty=int(input("enter quantity:"))#appending product into cart
                item=product_list[n]["name"]
                p=product_list[n]["price"]
                price=qty*p

                cart_list.append((item,qty,price))
                print("added to cart")

            elif n=="6":
                        #check out total
                total=0
                print("\ncheckout")

                for item,qty,price in cart_list:
                    print(item,qty,price)
                    total+=price

                print("total",total)

                print("\n1. UPI Payment")
                print("2. Card Payment")
                print("3. exit")

                pay_choice=input("Select payment method: ")

                payment_status=False

                if pay_choice=="3":#exiting the payment sections
                    print("Payment cancelled ")
                    continue

                if pay_choice=="1":#upi payment

                     upi=input("Enter UPI ID: ")

                     if validate_upi_format(upi):
                        print("UPI Payment Successful")
                        payment_status=True
                     else:
                        print("Invalid UPI")

                elif pay_choice=="2":#card payment

                    card=input("Enter Card Number: ")

                    if luhn_check(card):
                        print("Card Payment Successful ")
                        payment_status=True
                    else:
                        print("Invalid Card ")

                if payment_status==False:#payment failed and goes back 
                    print("Payment Failed ")
                    continue


                 #save order + bill
                bill = {
                    "user": current_user["email"],
                    "items": cart_list.copy(),
                    "total": total
                }

                 #load old orders
                with open("orders.json","r") as f:
                    all_orders = json.load(f)

                all_orders.append(bill)

                 #save updated orders
                with open("orders.json","w") as f:
                    json.dump(all_orders,f,indent=4)

                print("Order placed successfully ")

                order_list.append(cart_list.copy()) #appending order
                current_user["orders"]+=1 
                cart_list.clear()

                # update file
                with open("users.json","w") as f:
                    json.dump(login_data,f,indent=4)

            elif n=="0":
                break