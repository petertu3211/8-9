a=float(input("請輸入本金(單位:元):"))
b=float(input("請輸入年利率(%) :"))
c=float(input("請輸入存款期間(單位:年):"))
d = a * (1 + b / 100) ** c
print("到期本利和:", round(d, 2),"元")

