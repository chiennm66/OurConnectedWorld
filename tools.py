import random
import math
from datetime import datetime

# Rút tên ngẫu nhiên
def rut_ten(ds):
    return random.choice(ds)

# Xổ số mini (5 số từ 1-50)
def xo_so():
    return random.sample(range(1, 51), 5)

# Tính căn bậc hai
def can_bac_hai(x):
    return math.sqrt(x)

# Lấy số pi
def lay_pi():
    return math.pi

def dem_nguoc(ngay_thi):
    ngay_hien_tai = datetime.now()
    ngay_thi = datetime.strptime(ngay_thi, "%Y-%m-%d")
    so_ngay = (ngay_thi - ngay_hien_tai).days
    return so_ngay