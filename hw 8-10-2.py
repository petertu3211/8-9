a=float(input("攝氏溫度:"))
b=float(input("華氏溫度:"))
c=(b-32)*5/9
d=(a*9/5)+32
print("攝氏轉華氏:", round(d, 2),"℃")
print("華氏轉攝氏:", round(c, 2),"℉")