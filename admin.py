from data import login_data, product_list, order_list,dealer_requests
def adminPanel():
    while True:
        #show admin panels
        print("\n-------Admin Panel-------")
        print("1.add product")
        print("2.update product")
        print("3.delete product")
        print("4.display product")
        print("5.display all customers")
        print("6.display all orders")
        print("7.view dealer requests")
        print("0.exit")

        choice=input("enter your choice:")

        if choice=="1":                  #adding product
            pid=input("Enter product id:")
            name=input("Enter product name:")
            price=int(input("Enter price:"))
            product_list[pid]={"name":name,"price":price}
            print("Product added")

        elif choice=="2":                #update product
            pid=input("enter product id to update:")
            if pid in product_list:
                price=int(input("enter new price:"))
                product_list[pid]["price"]=price
                print("product updated")

        elif choice=="3":                 #delete product
            pid=input("enter product id to delete:")
            if pid in product_list:
                del product_list[pid]
                print("product deleted")

        elif choice=="4":                 #display product
            for i in product_list:
                print(i,product_list[i]["name"],product_list[i]["price"])

        elif choice=="5":                  #display all customer
            for u in login_data:
                if u["role"]=="user":
                    print(u["name"],u["email"],u["phone_no"],u["address"],"orders:",u["orders"])

        elif choice=="6":                  #display all order
            for o in order_list:
                print(o)
        elif choice=='7':                  #view dealer request
            if len(dealer_requests)==0:
                print("No dealer requests")
            else:
                for d in dealer_requests:
                    print(d["name"],d["email"])

                action=input("accept or deny: ")

                if action=="accept":
                    login_data.append({
                        "name":d["name"],
                        "email":d["email"],
                        "password":d["password"],
                        "role":"dealer"
                    })
                    print("Dealer approved")

                else:
                    print("Dealer denied")
         

        elif choice=="0":
            break