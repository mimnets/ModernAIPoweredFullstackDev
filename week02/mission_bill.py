
customer_name = str(input("Apnar Naam: "))
total_unit = int(input("Koto Unit: "))

if total_unit > 301:
    print(f"Total bill {(total_unit * 10) + 50 + (total_unit * 10 * 0.05) + (50 * 0.05)}")
elif total_unit <= 300 and total_unit >= 201 :
    print(f"Total bill {(total_unit * 8) + 50 + (total_unit * 8 * 0.05) + (50 * 0.05)}")
elif total_unit <= 200 and total_unit >= 151:
    print(f"Total bill {(total_unit * 7) + 50 + (total_unit * 7 * 0.05) + (50 * 0.05)}")
elif total_unit <= 150:
    print(f"Total bill {(total_unit / 2) * 5 + (total_unit / 2) * 7 + 50 + (total_unit * 5 * 0.05) + (50 * 0.05)}")
elif total_unit <= 75 and total_unit >= 1:
    print(f"Total bill {(total_unit * 5) + 50 + (total_unit * 5 * 0.05)}")
else: 
    print(f"Total bill {(total_unit * 1) + 50 + (total_unit * 0.05) + (50 * 0.05)}")
#print(total_unit)