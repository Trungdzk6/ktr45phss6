Quantity = int(input("Nhập số lượng tồn kho"))
if Quantity >= 50 : 
    print("Tình trạng: Hàng đầy kho")
elif 10 <= Quantity < 50 :
    print("Tình trạng: Mức an toàn")
elif Quantity < 10 :
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")


