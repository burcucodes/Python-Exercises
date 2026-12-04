# Project 4: Mini Market Basket
#Products and prices

products = {"apple": 3, "banana": 5, "bread": 2, "milk": 4}

basket=[]
total_price = 0

#Ask the user for 3 products
while len(basket)<3:
         
    product = input("Add a product to the basket!:").lower()

    if product in products:
                basket.append(product)
                total_price += products[product]
                print("Product added to basket.")
                
    else:
                 print("Product is not avaiable.")

#Display total price and basket
your_basket=",".join(basket)  
print(your_basket)                  
print(f"Total price: {total_price} TL")
