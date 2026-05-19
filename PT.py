print("--- HỆ THỐNG SÀNG LỌC ĐIỀU KIỆN PHẪU THUẬT ---")

# nhập dl từ bàn phím
age = int(input('Nhập tuổi bệnh nhân: '))
systolic = int(input('Nhập huyết áp tâm thu bệnh nhân: '))
blood_sugar = int(input("Nhập chỉ số đường huyết: "))

print("--- KẾT QUẢ SÀNG LỌC TIỀN PHẪU ---")

# xl điều kiện
if age < 0 or systolic < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ. Chỉ số sinh hiệu không thể mang giá trị âm!")
else:
    if age < 75:
        # ktra tiếp tuổi
        if 90 <= systolic <= 140:
            # ktra huyết áp
            if blood_sugar < 150: 
                print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
            else:
                print("TỪ CHỐI PHẪU THUẬT")
                print(f"Lý do: Chỉ số đường huyết cao ({blood_sugar} mg/dL).")
        else:
            print("TỪ CHỐI PHẪU THUẬT")
            print(f"Lý do: Huyết áp tâm thu không an toàn ({systolic} mmHg).")
    else:
        print("TỪ CHỐI PHẪU THUẬT")
        print(f"Lý do: Bệnh nhân đã vượt quá độ tuổi phẫu thuật an toàn ({age} tuổi.")