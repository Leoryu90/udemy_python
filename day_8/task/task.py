# def greet():
#     print("Hi")
#     print("I'm")
#     print("Ryu")

# greet()

# def greet_with_name(name):
#     print(f"Hi {name}")
#     print("I'm Ryu")
#     print(f"Nice to meet you {name}")

# greet_with_name("Any")

def greet_with(name, location):
    print(f"Hi {name}")
    print("I'm Ryu")
    print(f"Nice to meet you in {location}")

greet_with("Any", "Seoul")


n1 = "true"
name1 = "ryu"
t_count = 0

for i in range(4):
    t_count += name1.count(n1[i])

print(t_count)