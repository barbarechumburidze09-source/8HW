# squares_dict = {}

# for x in range(1, 11):
#     squares_dict[x] = x ** 2

#     print(squares_dict)

    

# squares_dict = {x: x ** 2 for x in range(1, 11)}

# # print(squares_dict)


products = [
    {"cola": {"price": 1.5, "quantity": 10}},
    {"fanta": {"price": 2.5, "quantity": 5}},
    {"snickers": {"price": 3.5, "quantity": 12}},
    {"water": {"price": 4.5, "quantity": 8}},
    {"beer": {"price": 6.5, "quantity": 5}}]

# print("პროდუქტების დასახელებები:")
# for item in products:
#     for name in item.keys():
#      print(name)


# total_value = 0

# for item in products:
#     for name,info in
#     item.items():
#     price = info["price"]
#     quantity = info["quantity"]
#     total_value += price * quantity

# print(f"\nყველა პროდუქტის საერთო ღირებულება: {total_value}")


fruit_counts = {}

while True:
    user_input = input("enter your favourite fruit:").strip().lower()

    if user_input == 'stop':break
    if user_input in fruit_counts:
        fruit_counts[user_input]  += 1
      
else:
    fruit_counts[user_input ] = 1
    
    print("\nშედეგი:")
    print(fruit_counts)