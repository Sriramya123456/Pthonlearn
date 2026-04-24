
# sum
def add():
    a = 10
    b = 20
    print(a+b)
add()
#square
def square():
    a = 4
    print(a*a)
square()

def squ():
    a = int(input("Enter a number: "))
    print("Square of the number is:", a * a)

squ()
#largest num
def largestnum():
    a = 12
    b = 33
    c = 497
    if a > b and a > c:
        print(a)
    elif b > a and b > c:
        print(b)
    else:
        print(c)
largestnum()

# 2nd type
def large():
    a = 35
    b = 23
    c = 4
    return max(a,b,c)
print(large())