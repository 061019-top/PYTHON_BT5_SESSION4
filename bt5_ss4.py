tong_so_hoa_don = 0
tong_doanh_thu = 0
so_hoa_don_lon = 0

tiep_tuc = input("Bạn sẵn sàng cho ca làm việc hôm nay chưa? (C/K): ")
while tiep_tuc.strip().upper() == "C":
    tong_so_hoa_don = tong_so_hoa_don + 1
    
    gia_tri = int(input(f"Khách hàng {tong_so_hoa_don} - Nhập giá trị hóa đơn: "))
    
    tong_doanh_thu = tong_doanh_thu + gia_tri
    
    if gia_tri >= 1000000:
        so_hoa_don_lon = so_hoa_don_lon + 1

    tiep_tuc = input("Có muốn nhập tiếp không? (C/K): ")
    print() 

print("--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
if tong_so_hoa_don > 0:
    ty_le = (so_hoa_don_lon / tong_so_hoa_don) * 100
    
    print(f"Tổng số hóa đơn đã xử lý: {tong_so_hoa_don} hóa đơn.")
    print(f"Tổng doanh thu ngày hôm nay: {tong_doanh_thu:,} VND.")
    print(f"Số hóa đơn lớn (>= 1,000,000 VND): {so_hoa_don_lon} hóa đơn.")
    print(f"Tỷ lệ hóa đơn lớn đạt: {ty_le:.1f}% trên tổng số đơn hàng.")
    
else:
    print("Hệ thống đóng cửa an toàn. Hôm nay không có hóa đơn nào được ghi nhận!")