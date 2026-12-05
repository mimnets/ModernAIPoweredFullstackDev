attempt = 0
amount = -1
while attempt < 3:
    pin = input("Pin: ")

    if pin == "1234":

        print("Pin sothik")
        break
    else:
        attempt = attempt + 1
    print(f"Vhul PIN! Sujog baki: {3 - attempt} ")

    if attempt == 3:
        print("Apnar card block kora hoyese")


while amount <= 0 or amount % 500 !=0:
    