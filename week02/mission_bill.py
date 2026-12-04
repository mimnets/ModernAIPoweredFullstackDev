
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
elif unit_koto <= 75:
    total_unit_cost = unit_koto * 5
elif unit_koto <= 200:
    total_unit_cost = 75 * 5 + ((unit_koto - 75) * 7)
elif unit_koto <= 300:
    total_unit_cost = (75 * 5) + (126 * 7) + ((unit_koto - 200) * 8)
else:
    total_unit_cost = (75 * 5) + (126 * 7) + (100 * 8) + ((unit_koto - 300) * 10)

total_vat = (total_unit_cost + demand_charge) * vat
bill_with_vat = total_unit_cost + demand_charge + total_vat

print(f"Hello {customer_name}, Apnar total bill: {bill_with_vat}")