#write a program to input electricity unit charges and calculate total electricity bill according to the given conditions
#50 units = rs 0.50/unit
#for next 100 units rs 0.75/unit
#for next 250 units rs 1.20/unit
#for unit above 250 rs 1.50/unit
#a addition of 20% is added to the bill

a = int(input("enter the units consumed"))
if a < 50:
    b=print("cost of the consumed current = ",a*0.50,"RS")
elif a > 50 and a <100:
    print("cost of the consumed current = ",a*0.75,"RS")
elif a > 100 and a < 200:
    print("cost of the consumed current = ",a*1.20,"RS")


print(b)
