
"""
1. Lỗi "ZeroDivisionError: division by zero" xảy ra vì tuyển thủ ShowMaker 
   có số mạng nằm xuống bằng 0 (Deaths = 0). Khi ép kiểu int("0") và đưa vào 
   mẫu số của phép tính KDA, Python gặp phép chia cho số 0 nên lập tức văng lỗi và sập app.

2. Nếu xóa ShowMaker, khi chạy đến Chovy chương trình sẽ văng lỗi "ValueError". 
   Vì số mạng chết của Chovy là chữ 'ba', hàm int('ba') không thể ép một chuỗi 
   chữ thành số nguyên được.

3. Đánh giá đặt tên biến: Cách đặt tên ds, x, n, k, d, a quá tối nghĩa, khó đọc.
   - Sửa lại theo Clean Code:
     + ds -> player_list (hoặc data)
     + x  -> player
     + n  -> name
     + k  -> kills
     + d  -> deaths
     + a  -> assists

4. Lợi ích của việc tách hàm calculate_kda theo nguyên tắc DRY:
   - Giúp code gọn gàng, dễ quản lý và bảo trì. 
   - Có thể tái sử dụng hàm này ở nhiều nơi khác trong hệ thống (như bảng xếp hạng, 
     hồ sơ cá nhân) mà không cần phải viết lại công thức tính toán nhiều lần.
"""

player_stats = [
    ("Faker", "10", "2", "8"),      
    ("ShowMaker", "15", "0", "10"), 
    ("Chovy", "12", "ba", "5")      
]

def calculate_kda(kills, deaths, assists):
    int_kills = int(kills)
    int_deaths = int(deaths)
    int_assists = int(assists)
    
    return (int_kills + int_assists) / int_deaths


def bxh_kda(data_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player in data_list:
        name = player[0]
        kills = player[1]
        deaths = player[2]
        assists = player[3]
        
        try:
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")
            
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            continue
            
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            continue

    print("--- HOÀN TẤT ---")

bxh_kda(player_stats)