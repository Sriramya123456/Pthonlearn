name = "ramya"
name = 3
print(name)

# same variables
a=b=c = "ramya"
print(a, b, c)
# differnt variables
a, b, c = 10, 20, 30
print(a, b, c)

a = 4
A = "ramya"
print(a)
print(A)
# area ofrectangle l*w
length = 2
width = 5
area = length * width
print("The area of rectangle is" , area)
print("The area of  rectangle is" + str(area)) # str + str(int)
#print("The area of  rectangle is", area, "where length is", length, "and width" , width, "!")
# string formatting
print(f"The area of  rectangle is {area} area where length is {length} and width {width}!")
#---bitwise operator
w = 5
e = 3
print(w & e)
print(w | e)
print(w ^ e)
print(~w)

#bitwise left and right
a = 5<<1
print(a)
b=5>>1
print(b)

