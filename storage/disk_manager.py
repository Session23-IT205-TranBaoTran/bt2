import math

def calculate_disk_blocks(size_bytes, block_size=4096):
    """
    Tính chính xác số lượng block bộ nhớ tiêu tốn bằng hàm làm tròn lên math.ceil.
    """
    if size_bytes <= 0:
        return 0
    return math.ceil(size_bytes / block_size)