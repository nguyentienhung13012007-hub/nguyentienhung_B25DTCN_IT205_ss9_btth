branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False] 

while True:
     choice=input('''
          ===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
        1. Hiển thị báo cáo doanh thu tổng hợp
        2. Thống kê chi nhánh Cao nhất / Thấp nhất
        3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
        4. Thoát chương trình
        ================================================
        Nhập lựa chọn của bạn (1-4): _
          ''')    
     match choice:
         case '1':
             print('---báo cáo doanh thu tổng hợp---')
             print(f'{'tên cơ sở' :<30} | {'doanh thu':<10} |{'trạng thái' :<10} ')
             print('-'*65)
             for i ,brance in enumerate(branch_names):
                print(f"{brance:<30} | {daily_revenues[i]:<10} | {'đạt' if target_achieved[i] else 'không đạt ':<10}")
             print('-'*65)
             print(f'=> Tổng doanh thu toàn vùng: {sum(daily_revenues)}VND')
         case '2':
            max_revenue=max(daily_revenues)
            min_revenue=min(daily_revenues)
            max_index=daily_revenues.index(max_revenue)
            min_index=daily_revenues.index(min_revenue)
            max_branch=branch_names[max_index]
            min_branch=branch_names[min_index]
            print(f"- cơ sở có doanh thu cao nhất : {max_branch}({max_revenue})")
            print(f"- cơ sở có doanh thu thấp nhất : {min_branch}({min_revenue})")
         case '3':
             failed_branches=[]
             for i,target in enumerate(target_achieved):
                 if not target:
                     failed_branches.append(branch_names[i])
             print(f"danh sách hỗ trợ tra cứu được: {failed_branches}")
         case 4:
             print('thoát chươnng trình')
             break
         case _:
             print('lỗi lựa chọn không hợp lệ vui lòng nhập lại số từ 1 đến 4!')
             