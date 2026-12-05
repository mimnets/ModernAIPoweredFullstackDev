def sum():
    print("vai vai tea store")

a = sum()
print(f"............")
b = sum()


#####################

def sum(value1,value2):
    sum_value = value1 + value2 #THIS VARIABLE CAN BE ANYTHING
    print(sum_value)


sum(20,5)

# Function with argument
def make_team(size="boro",sugar=2):
    return f"{size} cup chini {sugar} chamoch"

tea = make_team(sugar=5)

print(tea)

# 

def multi_value(*values):
    total = 0

    for v in values:
        total = total + v

    return total


    multi_value(10,20,23)

# dictionary

def order(item,**notes):

    print(f"order korlam {item}")
    for key, value in notes.items():
        print(f" - {key}, {value}")

order("monir", cha = 2)