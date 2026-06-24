import time,datetime as dt , os
def clear():os.system("cls" if os.name=="nt" else "clear")

class Drink:
    def __init__(self,num,name,price):
        self.num,self.name,self.price=num,name,price

    def display_menu(self):
        print(f"{self.num}. {self.name}: {self.price} LE ")

menu=(Drink(1,"Coffee",40),Drink(2,"Tea",20),Drink(3,"Juice",50),Drink(4,"Mint",15),Drink(5,"Water",5),Drink(6,"Pepsi",30))
orders=[]

def request_drink():
    while True:
        try:
            num_drink = int(input("Enter the num of drink: "))
            drink_found = False 
            
            for drink in menu:
                if drink.num == num_drink:
                    drink_found = True 
                    amount = int(input("Enter the amount: "))
                    
                    
                    if amount <= 0:
                        print("Amount must be greater than 0!")
                        time.sleep(1)
                        return
                        
                    receipt = {
                        "num": drink.num,                        
                        "name": drink.name,
                        "price": drink.price,
                        "time": dt.datetime.now().strftime("%H:%M:%S"),
                        "amount": amount,
                        "total": amount * drink.price,
                    }
                    orders.append(receipt)
                    print(f"{receipt['price']} x {amount} = {receipt['total']} LE")
                    print("Success!")
                    break 
            
           
            if not drink_found:
                print("Sorry, this drink was not found.")
                time.sleep(1.2)
                
            break  
            
        except ValueError:
            print("Enter digits only!")
            time.sleep(1)
while True:
    clear()
    print("welcome to our cafeْ".title())

    print("\nchoose an action: \n")  
    print("1. Place a Request")
    print("2. Show Your Orders")
    print("3. Exit\n")

    choice=input("enter your choice: ".title())
    clear()
    if choice=="1":
        print("*"*10,"MENU","*"*10,"\n")
        for drink in menu:
            drink.display_menu()
        print()
        request_drink()
        time.sleep(2)
    elif choice=="2":
        if len(orders)==0:
            print("sorry, you have not ordered any request yet ")
            time.sleep(1)
        else:
            for request in orders:
                for item in request:
                    print(f"{item}: {request[item]}")
                print("-"*10)
            input("\nContinue ")
    elif choice=="3":
        if orders:
            print("========== FINAL INVOICE ==========")
            grand_total=0
            for request in orders:
                grand_total+=request["total"]
            print(f"you purchased {grand_total}")
        print("Exiting ...")
        time.sleep(1)
        print("SEE YOU SOON")
        break
    else:
        print("invalid choice")
        time.sleep(1)