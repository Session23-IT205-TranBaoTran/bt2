# Import tường minh các hàm cần thiết theo đúng yêu cầu kiến trúc
from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

# Danh sách tệp tin truyền về từ phòng hậu kỳ (Sử dụng chuẩn snake_case)
raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"}, # Ngày lỗi
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
]

def main():
    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
    
    # Khởi tạo hạ tầng an toàn
    safe_create_dir("media_vault/audio")
    safe_create_dir("media_vault/video")
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    print("-" * 75)
    
    success_count = 0
    total_files = len(raw_files)
    
    for file_info in raw_files:
        filename = file_info["filename"]
        size_bytes = file_info["size_bytes"]
        upload_at = file_info["upload_at"]
        
        print(f"[TỆP TIN: {filename}]")
        
        # Kiểm tra tính hợp lệ của ngày tháng trước
        parsed_date = parse_and_inspect_date(upload_at)
        
        if parsed_date is None:
            print(f" + Trạng thái phân loại: 🔴 THẤT BẠI (Lỗi: Định dạng ngày upload '{upload_at}' không tồn tại)")
            print()
            continue
            
        # Nếu ngày hợp lệ, tiến hành tính toán block và phân loại định dạng tệp
        blocks = calculate_disk_blocks(size_bytes)
        file_extension = filename.split(".")[-1].lower()
        
        if file_extension == "mp3":
            category = "audio"
            status_icon = "HỢP LỆ (Lưu trữ vào thư mục 'audio')"
        elif file_extension == "mp4":
            category = "video"
            status_icon = "HỢP LỆ (Lưu trữ vào thư mục 'video')"
        else:
            category = "unknown"
            status_icon = "CẢNH BÁO (Định dạng lạ)"
            
        # In báo cáo chi tiết chuẩn mẫu đầu ra
        print(f" + Dung lượng thực tế: {size_bytes:,} Bytes")
        print(f" + Số khối phân vùng (4KB Block): {blocks} Blocks")
        print(f" + Trạng thái phân loại: {status_icon}")
        print()
        
        success_count += 1

    print("========================================================")
    print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{total_files} tệp tin thành công. Hệ thống ổn định.")

if __name__ == "__main__":
    main()