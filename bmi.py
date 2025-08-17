height=float(input("請輸入身高(cm):"))
wetght=float(input("請輸入體重(kg):"))
bmi = wetght / (height / 100) ** 2  
print("BMI:", round(bmi, 2))  