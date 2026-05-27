total_invoices = 0
total_revenue = 0
large_bill = 0

while True:
    invoice_value = int(input(f"Khách hàng {total_invoices+1} - Nhập giá trị hóa đơn: "))
    total_invoices+=1
    total_revenue += invoice_value
    if invoice_value >= 1000000:
        large_bill+=1
    choice = input("Có muốn tiếp tục không? (C/K): ")
    if choice == "K" or choice == "k":
        break
print("--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKET STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {total_invoices} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {total_revenue:,} VNĐ.")
print(f"Số hóa đơn lớn (>= 1,000,000 VNĐ): {large_bill} hóa đơn.")
print(f"Tỷ lệ hóa lớn đạt: {(large_bill/total_invoices)*100:.1f}% trên tổng số đơn hàng.")