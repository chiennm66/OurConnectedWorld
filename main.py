import tools

ds = ["An", "Bình", "Chi", "Dũng", "Em"]

print("Học sinh được chọn:", tools.rut_ten(ds))

print("Căn bậc hai của 16:", tools.can_bac_hai(16))
print("Giá trị pi:", tools.lay_pi())

ngay = input("Nhập ngày thi (yyyy-mm-dd): ")
print("Còn lại:", tools.dem_nguoc(ngay), "ngày")