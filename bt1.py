
branches = 3
months = 3

revenue = []


for i in range(branches):   
    branch_data = []
    print(f"\n--- Chi nhánh {i+1} ---")
    
    for j in range(months):  # trong mỗi chi nhánh -> duyệt tháng
        money = int(input(f"Nhập doanh thu tháng {j+1}: "))
        branch_data.append(money)
    
    revenue.append(branch_data)

print("\n-------- KẾT QUẢ --------")

for i in range(branches):       
    for j in range(months):  
        print(f"Chi nhánh {i+1}, tháng {j+1}: {revenue[i][j]} triệu đồng")