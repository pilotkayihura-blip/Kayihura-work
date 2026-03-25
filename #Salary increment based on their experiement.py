
Salary=int(input ("your initial Salary"))
Experience=int(input("years of Experience"))
if Experience >= 10:
    New_Salary=Salary*1.5
    print ("New Salary is",New_Salary )
elif Experience >= 5:
    New_Salary=Salary*1.2
    print ("New Salary is",New_Salary)
else:
    print ("there is no Salary")