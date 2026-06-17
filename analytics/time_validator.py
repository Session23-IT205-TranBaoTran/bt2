from datetime import datetime

def parse_and_inspect_date(date_str):
    """
    Bẫy lỗi dữ liệu ngày tháng không hợp lệ bằng try-except.
    Nếu lỗi sẽ trả về None để không làm sập chương trình.
    """
    try:
        valid_date = datetime.strptime(date_str, "%Y-%m-%d")
        return valid_date
    except ValueError:
        # Trả về None để báo hiệu chuỗi ngày không hợp lệ
        return None