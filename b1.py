raw_logs       = []  
processed_logs = [] 

def clean_and_load_logs():
    global raw_logs

    print("--- NẠP DỮ LIỆU LOG ---")
    raw_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    remove_chars = "!@#$"
    mapping_table = str.maketrans("", "", remove_chars)
    cleaned_string = raw_input.translate(mapping_table)

    raw_logs = cleaned_string.split(";")

    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")


def filter_danger_logs():
    global processed_logs
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return
    print("--- LỌC CẢNH BÁO ---")

    processed_logs = [
        log for log in raw_logs
        if "error" in log.lower() or "critical" in log.lower()]

    if not processed_logs:
        print("Không tìm thấy cảnh báo nguy hiểm nào.")
        return
    print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
    for log in processed_logs:
        print(f"  - {log}")

def mask_ip_in_log(log_line):

    tokens = log_line.split() 

    masked_tokens = []
    for token in tokens:
        parts = token.split(".")
        if len(parts) == 4:
            masked_ip = ".".join(parts[:2]) + ".*.*"
            masked_tokens.append(masked_ip)
        else:
            masked_tokens.append(token)

    return " ".join(masked_tokens)

def mask_all_ips():
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return []

    if not processed_logs:
        print("Chưa có log nguy hiểm, vui lòng thực hiện chức năng 2.")
        return []

    print("--- MÃ HÓA IP ---")
    masked_logs = [mask_ip_in_log(log)]
    print("Báo cáo log an toàn:")
    for index, log in enumerate(masked_logs, start=1):
        print(f"  {index}. {log}")

    return masked_logs


while True:
    choice = int(input("""============= SECURITY LOG ANALYZER =============
1. Nhập và làm sạch dữ liệu Log thô
2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)
3. Mã hóa địa chỉ IP (Masking)
4. Đóng hệ thống
=================================================
Chọn chức năng (1-4):"""))
    
    match choice:
        case "1":
            clean_and_load_logs()
        case "2":
            filter_danger_logs()
        case "3":
            mask_all_ips()
        case "4":
            print("Hệ thống đã đóng. Tạm biệt!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 4.")