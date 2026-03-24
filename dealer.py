from data import login_data, dealer_requests, product_list, order_list
def dealerPanel():
    while True:

        print("\n1 Register Dealer")
        print("2 Dealer Login")
        print("0 Exit")

        ch=input("Enter choice: ")

        if ch=="1":

            name=input("Name: ")
            email=input("Email: ")
            password=input("Password: ")
            phone=input("Phone: ")

            request={
            "name":name,
            "email":email,
            "password":password,
            "phone":phone,
            "status":"pending"
        }

            dealer_requests.append(request)

            print("Request sent to admin")

        elif ch=="2":

            email=input("Email: ")
            password=input("Password: ")

            found=False

            for u in login_data:
                if u.get("role")=="dealer" and u["email"]==email and u["password"]==password:
                    found=True
                    dealer_email=email
                    break

            if not found:
                print("Dealer not approved")
                continue
        
            while True:

                print("\n-----Dealer Panel-----")
                print("1 Add Product")
                print("2 Display My Products")
                print("3 Show My Product Sales")
                print("4 Show All Orders of This Dealer")
                print("0 Exit")

                c=input("Enter choice: ")

                #add product
                if c=="1":

                    pid=input("Product ID: ")
                    name=input("Product name: ")
                    price=int(input("Price: "))
                    product_list[pid]={
                        "name":name,
                        "price":price,
                        "dealer":dealer_email
                    }

                    print("Product added")

                #display dealer products
                elif c=="2":
                    print("\nMy Products")

                    for i in product_list:
                        if product_list[i].get("dealer") == dealer_email:
                            print(i,product_list[i]["name"],product_list[i]["price"])

                #displat sales
                elif c=="3":

                    total_sales=0

                    for o in order_list:
                        if o["dealer"]==dealer_email:
                            total_sales+=o["qty"]

                    print("Total products sold:",total_sales)

                #display orders
                elif c=="4":

                    print("\nOrders of my products")

                    for o in order_list:
                        if o["dealer"]==dealer_email:
                            print(o["product"],"Qty:",o["qty"],"Price:",o["price"])

                elif c=="0":
                    break

        elif ch=="0":
            break