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