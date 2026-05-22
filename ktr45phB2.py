total_defects = 0 
while True:
    defect_count = int(input("nhập số lượng hàng lỗi của từng quầy: "))
    if defect_count == -1:
        break
    total_defects += defect_count
print(f"Tổng số hàng lỗi thu hồi trong ngày là:  {total_defects}")