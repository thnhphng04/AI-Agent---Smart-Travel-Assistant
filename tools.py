from langchain_core.tools import tool

FLIGHTS_DB = {
    ("Hà Nội", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "07:20", "price": 1450000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "14:00", "arrival": "15:20", "price": 2800000, "class": "business"},
        {"airline": "VietJet Air", "departure": "08:30", "arrival": "09:50", "price": 890000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "11:00", "arrival": "12:20", "price": 1200000, "class": "economy"},
    ],

    ("Hà Nội", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "07:00", "arrival": "09:15", "price": 2100000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "10:00", "arrival": "12:15", "price": 1350000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "16:00", "arrival": "18:15", "price": 1100000, "class": "economy"},
    ],

    ("Hà Nội", "Hồ Chí Minh"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "08:10", "price": 1600000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "07:30", "arrival": "09:40", "price": 950000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "12:00", "arrival": "14:10", "price": 1300000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "18:00", "arrival": "20:10", "price": 3200000, "class": "business"},
    ],

    ("Hồ Chí Minh", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "09:00", "arrival": "10:20", "price": 1300000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "13:00", "arrival": "14:20", "price": 780000, "class": "economy"},
    ],

    ("Hồ Chí Minh", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "08:00", "arrival": "09:00", "price": 1100000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "15:00", "arrival": "16:00", "price": 650000, "class": "economy"},
    ],
}

HOTELS_DB = {
    "Đà Nẵng": [
        {"name": "Mường Thanh Luxury", "stars": 5, "price_per_night": 1800000, "area": "Mỹ Khê", "rating": 4.5},
        {"name": "Sala Danang Beach", "stars": 4, "price_per_night": 1200000, "area": "Mỹ Khê", "rating": 4.3},
        {"name": "Fivitel Danang", "stars": 3, "price_per_night": 650000, "area": "Sơn Trà", "rating": 4.1},
        {"name": "Memory Hostel", "stars": 2, "price_per_night": 250000, "area": "Hải Châu", "rating": 4.6},
        {"name": "Christina's Homestay", "stars": 2, "price_per_night": 350000, "area": "An Thượng", "rating": 4.7},
    ],

    "Phú Quốc": [
        {"name": "Vinpearl Resort", "stars": 5, "price_per_night": 3500000, "area": "Bãi Dài", "rating": 4.4},
        {"name": "Sol by Meliá", "stars": 4, "price_per_night": 1500000, "area": "Bãi Trường", "rating": 4.2},
        {"name": "Lahana Resort", "stars": 3, "price_per_night": 800000, "area": "Dương Đông", "rating": 4.0},
        {"name": "9Station Hostel", "stars": 2, "price_per_night": 200000, "area": "Dương Đông", "rating": 4.5},
    ],

    "Hồ Chí Minh": [
        {"name": "Rex Hotel", "stars": 5, "price_per_night": 2800000, "area": "Quận 1", "rating": 4.3},
        {"name": "Liberty Central", "stars": 4, "price_per_night": 1400000, "area": "Quận 1", "rating": 4.1},
        {"name": "Cochin Zen Hotel", "stars": 3, "price_per_night": 550000, "area": "Quận 3", "rating": 4.4},
        {"name": "The Common Room", "stars": 2, "price_per_night": 180000, "area": "Quận 1", "rating": 4.6},
    ],
}

@tool
def search_flights(origin: str, destination: str) -> str:
    """
    Tìm kiếm các chuyến bay giữa hai thành phố.
    Tham số:
    - origin: thành phố khởi hành (VD: 'Hà Nội', 'Hồ Chí Minh')
    - destination: thành phố đến (VD: 'Đà Nẵng', 'Phú Quốc')
    Trả về danh sách chuyến bay với hãng, giờ bay, giá vé.
    Nếu không tìm thấy tuyến bay, trả về thông báo không có chuyến.
    """
    # 1. Tra cứu FLIGHTS_DB với key (origin, destination)
    flights = FLIGHTS_DB.get((origin, destination))

    # 2. Nếu tìm thấy -> format danh sách chuyến bay dễ đọc, bao gồm giá tiền
    if flights:
        result = f"Danh sách chuyến bay từ {origin} đến {destination}:\n"
        for f in flights:
            # Định dạng giá tiền có dấu chấm phân cách (VD: 1.450.000đ)
            formatted_price = f"{f['price']:,}".replace(",", ".") + "đ"
            # Sử dụng 'departure' cho giờ bay theo schema của FLIGHTS_DB
            result += f"- Hãng: {f['airline']} | Giờ bay: {f['departure']} | Giá vé: {formatted_price}\n"
        return result.strip()

    # 3. Nếu không tìm thấy -> thử tra ngược (destination, origin) xem có không.
    reverse_flights = FLIGHTS_DB.get((destination, origin))
    if reverse_flights:
        return f"Hiện không có chuyến bay thẳng từ {origin} đến {destination}. Tuy nhiên, có chuyến bay chiều ngược lại từ {destination} về {origin}. Bạn có muốn tham khảo không?"

    # 4. Nếu cũng không có -> "Không tìm thấy chuyến bay từ X đến Y."
    return f"Không tìm thấy chuyến bay từ {origin} đến {destination}."

@tool
def search_hotels(city: str, max_price_per_night: int = 99999999) -> str:
    """Tìm kiếm khách sạn tại một thành phố, có thể lọc theo giá tối đa mỗi đêm.
    Tham số:
    - city: tên thành phố (VD: 'Đà Nẵng', 'Phú Quốc', 'Hồ Chí Minh')
    - max_price_per_night: giá tối đa mỗi đêm (VNĐ), mặc định không giới hạn
    Trả về danh sách khách sạn phù hợp với tên, số sao, giá, khu vực, rating.
    """
    hotels = HOTELS_DB.get(city, [])
    
    filtered_hotels = [h for h in hotels if h["price_per_night"] <= max_price_per_night]
    filtered_hotels.sort(key=lambda x: x["rating"], reverse=True)
    
    if not filtered_hotels:
        return f"Không tìm thấy khách sạn tại {city} với giá dưới {max_price_per_night}/đêm. Hãy thử tăng ngân sách."
    
    result = []
    for h in filtered_hotels:
        result.append(f"- {h['name']} ({h['stars']} sao, rating {h['rating']}) khu vực {h['area']}: {h['price_per_night']} VNĐ")
    
    return "\n".join(result)

@tool
def calculate_budget(total_budget: int, expenses: str) -> str:
    """
    Tính toán ngân sách còn lại sau khi trừ các khoản chi phí.
    Tham số:
    - total_budget: tổng ngân sách ban đầu (VNĐ)
    - expenses: chuỗi mô tả các khoản chi, mỗi khoản cách nhau bởi dấu phẩy, 
      định dạng 'tên_khoản:số_tiền' (VD: 'vé_máy_bay:890000,khách_sạn:650000')
    Trả về bảng chi tiết các khoản chi và số tiền còn lại. 
    Nếu vượt ngân sách, cảnh báo rõ ràng số tiền thiếu.
    """
    try:
        if not expenses.strip():
            return f"Ngân sách: {total_budget:,}đ\nCòn lại: {total_budget:,}đ".replace(",", ".")
        
        items = expenses.split(",")
        parsed_expenses = []
        total_spent = 0
        
        for item in items:
            if ":" not in item:
                return f"Lỗi định dạng: '{item}' thiếu dấu ':'. Vui lòng dùng định dạng 'tên_khoản:số_tiền'."
            
            name, price_str = item.split(":", 1)
            name = name.strip().replace("_", " ").capitalize()
            try:
                price = int(price_str.strip())
                parsed_expenses.append((name, price))
                total_spent += price
            except ValueError:
                return f"Lỗi định dạng: Giá tiền cho '{name}' không phải là số hợp lệ."

        remaining = total_budget - total_spent
        
        # Formatting function
        fmt = lambda n: f"{n:,}".replace(",", ".") + "đ"
        
        result = "Bảng chi phí:\n"
        for name, price in parsed_expenses:
            result += f" - {name}: {fmt(price)}\n"
        
        result += "---\n"
        result += f"Tổng chi: {fmt(total_spent)}\n"
        result += f"Ngân sách: {fmt(total_budget)}\n"
        
        if remaining >= 0:
            result += f"Còn lại: {fmt(remaining)}"
        else:
            result += f"Vượt ngân sách {fmt(abs(remaining))}! Cần điều chỉnh."
            
        return result
        
    except Exception as e:
        return f"Đã xảy ra lỗi khi tính toán ngân sách: {str(e)}"