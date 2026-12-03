#student extra 5 taka 
#500 taka theke shuru
#minimum 100 

bill = int(input("Bill: "))

is_student = input("Y or N likhbo")
student = False

if is_student == "Y" or is_student =="y":
    student = True

if bill >= 500 and student:
   print(f"chaar peyecho {bill-50} taka")
elif bill >= 400 and student:
   print(f"chaar peyecho {bill-40} taka")
elif bill >= 300 and student:
   print(f"chaar peyecho {bill-30} taka")
elif bill >= 200 and student:
   print(f"chaar peyecho {bill-20} taka")
elif bill >= 100 and student:
    print(f"chaar peyecho {bill-10} taka")
else:
   print(f"Kono chaar nai")