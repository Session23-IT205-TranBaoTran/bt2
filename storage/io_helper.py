import os

def safe_create_dir(path):
    """
    Khởi tạo thư mục một cách an toàn. 
    Nếu thư mục cha hoặc con đã tồn tại thì tự động bỏ qua.
    """
    os.makedirs(path, exist_ok=True)