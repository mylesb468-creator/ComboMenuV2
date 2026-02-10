# Myles Bryant
# Bootleg Sonic Combo Menu Project V2
print("""  
  ▄▄▖ ▗▄▖ ▗▖  ▗▖▗▄▄▄▖ ▗▄▄▖
▐▌   ▐▌ ▐▌▐▛▚▖▐▌  █  ▐▌   
 ▝▀▚▖▐▌ ▐▌▐▌ ▝▜▌  █  ▐▌   
▗▄▄▞▘▝▚▄▞▘▐▌  ▐▌▗▄█▄▖▝▚▄▄▖
""")
x = input("What is your name, customer? ")
total = 0.0
menu = (
    "Menu:\n1. Chicken Sandwich\t $6.30\n2. Cheese Burger\t $6.80\n3. Bootleg Baconator\t $7.00\n-------------------------------------------------")
menu_drink = (
    "Menu:\n1. Fruit Punch\t $3.30\n2. Ice Tea\t $3.80\n3. Sprite\t $1.50\n-------------------------------------------------")
# New variables
order = ["", "No Bev\n", "No Fries\n", 0]
s_index = 0
b_index = 1
f_index = 2
k_index = 3
# 1
user_a = False
print(menu)
print("Welcome to Sonic!\n")
# SANDWICH
user_sand = int(input(f"What # sandwich would you like, {x}? "))
while user_a is False:
    if user_sand == 1:
        total += 6.30
        order[s_index] = "1. Chicken Sandwich\t $6.30\n"
        print("One chicken sandwich coming up.\n")
        user_a = True
    elif user_sand == 2:
        total += 6.80
        order[s_index] = "2. Cheese Burger\t $6.80\n"
        print("One cheese burger coming up.\n")
        user_a = True
    elif user_sand == 3:
        total += 7
        order[s_index] = "3. Bootleg Baconator\t $7.00\n"
        print("One bootleg baconator coming up.\n")
        user_a = True
    else:
        print(f"\033[1mWe don't serve a #{user_sand} here, bucko.\033[0m\n")

# 2
user_b = False
# BEVERAGE TYPE
while user_b is False:
    want_bev = input("Would you like a beverage (Yes or No)? ")
    if want_bev.lower() in "no":
        print("Ok, no drink for you.\n")
        user_b = True
        user_bs = True

    if want_bev.lower() in "yes":
        print(menu_drink)
        user_bev = int(input(f"What # beverage would you like, {x}? "))

        if user_bev == 1:
            total += 3.30
            order[b_index] = "1. Fruit Punch\t $3.30\n"
            print("One Fruit Punch coming up.\n")
            user_b = True
        elif user_bev == 2:
            total += 3.80
            order[b_index] = "2. Ice Tea\t $3.80\n"
            print("One Ice Tea coming up.\n")
            user_b = True
        elif user_bev == 3:
            total += 1.50
            order[b_index] = "3. Sprite\t $1.50\n"
            print("One Sprite coming up.")
            user_b = True
        else:
            print(f"\033[1mWe don't serve a #{user_bev} here, bruh.\033[0m\n")

user_bs = False
# BEVERAGE SIZE
if want_bev.lower() in "no":
    user_bs = True

while user_bs is False:
    want_sizeb = input("What size would you like (small, medium, or large)? ")
    if want_sizeb.lower() in "Ss":
        total += .80
        print(f"One small #{user_bev} coming up.\n")
        user_bs = True
    elif want_sizeb.lower() in "Mm":
        total += 1.30
        print(f"One medium #{user_bev} coming up.\n")
        user_bs = True
    elif want_sizeb.lower() in "Ll":
        total += 2.50
        print(f"One large #{user_bev} coming up.\n")
        user_bs = True
    else:
        print(f"\033[1mWe don't serve a size {want_sizeb} here, bruh.\033[0m\n")

# 3
user_f = False
# FRIES
want_fry = input("Would you like a side of fries? \n")
while user_f is False:
    if want_fry.lower() in "yes":
        user_fry = input(f"What size fry would you like, (small, medium, or large) {x}? ")

        if user_fry.lower() in "Ss":
            mega_size = input("Would you like to megasize those fries perchance?")
            if mega_size.lower() in "yes":
                total += 2.00
                order[f_index] = "Megasized Fry\t $2\n"
                print("Congrats! YOU CHOSE TO MEGASIZE!!!\n")
                user_f = True
            if mega_size.lower() in "no":
                total += .50
                order[f_index] = "Small Fry\t $0.50\n"
                print(f"One small fry coming up, {x}.\n")
                user_f = True

        elif user_fry.lower() in "Mm":
            total += .90
            order[f_index] = "Medium Fry\t $0.90\n"
            print(f"One medium fry coming up, {x}.\n")
            user_f = True
        elif user_fry.lower() in "Ll":
            total += 1.00
            order[f_index] = "Large Fry\t $1\n"
            print(f"One large fry coming up, {x}.\n")
            user_f = True

        else:
            print(f"\033[1mWe don't serve a #{user_bev} here, bruh.\033[0m\n")
    elif want_fry.lower() in "no":
        print("You chose no fries.")
        user_f = True
    else:
        print(f"Yes or No, {x}.")
        want_fry = input("Would you like a side of fries? \n")

# 4
user_k = int(input(f"How many ketchup packets do you want, {x}? "))
# KETCHUP PACKETS
ketchup_amount = user_k * .25
order[k_index] = user_k
print(f"You got ${ketchup_amount} worth of ketchup packets.\n")
total += ketchup_amount

if want_bev.lower() in "yes" and want_fry.lower() in "yes":
    total -= 1.0
    print(f"You got a dollar off a full combo, {x}.")

print("Here's your order!\n------------------------------------")
print("Loading Receipt...\n")

i = 1
for item in order:
    if i == 4:
        print(f"Item #{i}: {item} ketchup packets\t ${ketchup_amount}")
    else:
        print(f"Item #{i}: {item}")
        i += 1

print(f"\033[1m${total:.2f}\033[0m")
