#if
age = 19
if age >= 18:
    print("Eligible to  vote")
    print("Thank you")

#if-else
age = 10
if age >= 18:
    print("Eligible to  vote")
else:
    print("Not eligible")
    print("Thank you")
#if-elif-else
marks = 75
if marks>=90:
    print("Grade A")
elif marks>=70:
    print("Grade B")
elif marks>=50:
    print("Grade C")
else:
    print("fail")
#nested if
free_tonight = True
friends_available = False

if free_tonight:
    if friends_available:
        print("Go out for dinner with friends!")
    else:
        print("Order food and watch a movie.")
else:
    print("Continue")
#match   
day = 3
match day:
    case 1: print("Mon")
    case 2: print("Tue")
    case 3: print("Wed")
    case 4: print("Thu")
    case _: print("Invalid day")
# 3,4,5- summer 6,7,8-rainly 9,10,11,11,12-winter
month = 14
match month:
    case 3 | 4 | 5:
        print("Summer")
    case 6 | 7 | 8:
        print("Rainy")
    case 9 | 10 | 11 | 12:
        print("Winter")
    case _:
        print("Invalid season")
