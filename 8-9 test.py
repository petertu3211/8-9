# 輸入月份，顯示對應的星座

def get_zodiac(month):
    zodiac_dict = {
        1: "摩羯座/水瓶座",
        2: "水瓶座/雙魚座",
        3: "雙魚座/牡羊座",
        4: "牡羊座/金牛座",
        5: "金牛座/雙子座",
        6: "雙子座/巨蟹座",
        7: "巨蟹座/獅子座",
        8: "獅子座/處女座",
        9: "處女座/天秤座",
        10: "天秤座/天蠍座",
        11: "天蠍座/射手座",
        12: "射手座/摩羯座"
    }
    return zodiac_dict.get(month, "請輸入有效的月份 (1-12)")

try:
    month = int(input("請輸入月份 (1-12): "))
    print("對應的星座是:", get_zodiac(month))
except ValueError:
    print("請輸入正確的數字月份。")