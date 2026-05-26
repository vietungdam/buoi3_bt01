print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")

# Lỗi ở đây đơn giản là do sai thứ tự sắp xếp điều kiện.

# Lệnh if-elif quét từ trên xuống dưới, thấy điều kiện nào đúng đầu tiên là nó "chốt" luôn và bỏ qua toàn bộ phần bên dưới.

# Khi bệnh nhân có nhịp tim 135, máy đọc đến dòng đầu tiên if heart_rate > 100 là đã thấy đúng rồi. Thế là nó lập tức báo YELLOW và kết thúc, hoàn toàn ngó lơ dòng > 120 (mức RED) nằm ở dưới.

# Nguyên tắc là phải ưu tiên kiểm tra trường hợp hẹp hoặc nguy hiểm nhất trước.chỉ cần đảo nhánh > 120 lên trên nhánh > 100 là hệ thống sẽ chạy chuẩn xác