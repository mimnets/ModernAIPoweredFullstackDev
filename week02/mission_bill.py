
# Input - Customer Name
customer_name = str(input("Apnar Naam: "))
# Input - Total Unit
unit_koto = int(input("Koto Unit: "))

# Total unit set to zero initially
total_unit_cost = 0
# Demand charge
demand_charge = 50

# VAT - 5% of total Electricity Cost + Demand Chage 
vat = 0.05
total_vat = 0
if unit_koto == 0:
    total_unit_cost = unit_koto * 1    
elif unit_koto >= 1 and unit_koto <= 75:
    total_unit_cost = unit_koto * 5
elif unit_koto >= 76 and unit_koto <= 200:
    total_unit_cost = 75 * 5 + ((unit_koto - 75) * 7)
elif unit_koto >= 201 and unit_koto <= 300:
    total_unit_cost = (75 * 5) + (126 * 7) + ((unit_koto - 201) * 8)
else:
    total_unit_cost = unit_koto * 10

total_vat = (total_unit_cost + demand_charge) * vat
bill_with_vat = total_unit_cost + demand_charge + total_vat

print(f"Hello {customer_name}, Apnar total bill: {bill_with_vat}")

# if total_unit > 301:
#     print(f"Total bill {(total_unit * 10) + 50 + (total_unit * 10 * 0.05) + (50 * 0.05)}")
# elif total_unit <= 300 and total_unit >= 201 :
#     print(f"Total bill {(total_unit * 8) + 50 + (total_unit * 8 * 0.05) + (50 * 0.05)}")
# elif total_unit <= 200 and total_unit >= 151:
#     print(f"Total bill {(total_unit * 7) + 50 + (total_unit * 7 * 0.05) + (50 * 0.05)}")
# elif total_unit <= 150:
#     print(f"Total bill {(total_unit / 2) * 5 + (total_unit / 2) * 7 + 50 + (total_unit * 5 * 0.05) + (50 * 0.05)}")
# elif total_unit <= 75 and total_unit >= 1:
#     print(f"Total bill {(total_unit * 5) + 50 + (total_unit * 5 * 0.05)}")
# else: 
#     print(f"Total bill {(total_unit * 1) + 50 + (total_unit * 0.05) + (50 * 0.05)}")
#print(total_unit)