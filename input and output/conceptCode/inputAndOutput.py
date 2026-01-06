# print('hello how are you')
# print(12)
name = "shivam"
age = "21"
# print(name,age)

# print('hello my name is ', name, 'and my age is ', age) - normal way

# formated string
# print(f"hello my name is {name} and my age is {age}")

# taking input from user
# input - ka default datatype string hota hai
# input jo value input leta hai user se vo garbage collection mein save hoti hai
name = input("Enter your name: ")
age = int(input("Enter your age: "))
print("hello my name is", name, "and my age is", age)
print(type(name))
print(type(age))