"""DAY 2 OF 100DAYS
PYTHON PROJECT""" 
print("\n===MINI SHOPING CART===")

products =["Rice","Bread","Milk","Wheat"]
price = [25,20,30,80]

cart = []
total=0

while True:
    print("\nAvailable Products:")
    for i in range(len(products)):
        print(i+1,"._.",products[i],"-RS",price[i])
        
    print("5.Exit")
    
    choice = int(input("Enter Product NO:")) 
    
    if choice >= 1 and choice<=4:
        cart.append(products[choice-1])
        total = total + price[choice-1]
        print(products[choice-1],"ADDED TO CART")
        
    elif choice == 5:
        break
    else:
        print("INVALIDE CHOICE")  
        
print("===YOUR CART===")
if len(cart)==0:
    print("YOUR CART IS EMPTY")
else:
    for item in cart:
        print("_",item) 
        
    print("Total Amount + RS",total)
    
print("\nTHANK YOU FOR SHOPPING WITH US")