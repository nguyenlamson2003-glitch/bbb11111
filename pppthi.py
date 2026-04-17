import tkinter as tk
from tkinter import messagebox

# --- HẰNG SỐ CẤU HÌNH (Thể hiện sự chuyên nghiệp) ---
FONT_TITLE = ("Segoe UI", 15, "bold")
FONT_LABEL = ("Segoe UI", 11)
FONT_RESULT = ("Consolas", 28, "bold") # Font kết quả kiểu máy tính
COLOR_RED = "#FF0000"
COLOR_PRIMARY = "#2C3E50"

def khoi_tao_ung_dung():
    root = tk.Tk()
    root.title("Công cụ chuyển đổi nhiệt độ v2.0")
    root.geometry("400x450")
    root.configure(bg="#ECF0F1")

    # --- CÂU 1: Ràng buộc StringVar ---
    nhiet_do_var = tk.StringVar()
    
    # --- CÂU 2: Biến lưu trữ chiều chuyển đổi ---
    chieu_doi_var = tk.StringVar(value="CEL_TO_FAH")

    # --- CÂU 3 & 4: Hàm xử lý chính ---
    def xu_ly_chuyen_doi():
        try:
            # Lấy giá trị từ StringVar
            gia_tri_nhap = nhiet_do_var.get()
            celsius = float(gia_tri_nhap)
            
            ket_qua = 0.0
            don_vi = ""

            # Kiểm tra Radiobutton (Câu 2)
            if chieu_doi_var.get() == "CEL_TO_FAH":
                ket_qua = (celsius * 9/5) + 32
                don_vi = "°F"
            else:
                ket_qua = celsius + 273.15
                don_vi = "K"

            # Hiển thị kết quả (Câu 4)
            lbl_hien_thi.config(text=f"{ket_qua:.2f} {don_vi}")

            # Đổi màu đỏ khi nhiệt độ âm (Câu 4)
            if ket_qua < 0:
                lbl_hien_thi.config(fg=COLOR_RED)
            else:
                lbl_hien_thi.config(fg=COLOR_PRIMARY)

        except ValueError:
            # Bắt lỗi nhập liệu (Câu 3)
            messagebox.showerror("Lỗi dữ liệu", "Giá trị nhập vào phải là con số!")
            nhiet_do_var.set("") # Reset ô nhập

    # --- XÂY DỰNG GIAO DIỆN (UI) ---
    tk.Label(root, text="CHUYỂN ĐỔI NHIỆT ĐỘ", font=FONT_TITLE, bg="#ECF0F1", fg=COLOR_PRIMARY).pack(pady=20)

    # Khung nhập liệu
    frame_input = tk.Frame(root, bg="#ECF0F1")
    frame_input.pack(pady=10)
    
    tk.Label(frame_input, text="Celsius:", font=FONT_LABEL, bg="#ECF0F1").pack(side="left")
    # Gán StringVar vào Entry (Câu 1)
    entry_c = tk.Entry(frame_input, textvariable=nhiet_do_var, font=FONT_LABEL, width=15, bd=2)
    entry_c.pack(side="left", padx=10)

    # Group chọn đơn vị (Câu 2)
    frame_radio = tk.LabelFrame(root, text=" Đơn vị đích ", font=FONT_LABEL, bg="#ECF0F1", padx=20, pady=10)
    frame_radio.pack(pady=20, padx=20, fill="x")

    tk.Radiobutton(frame_radio, text="Fahrenheit (°F)", variable=chieu_doi_var, 
                   value="CEL_TO_FAH", bg="#ECF0F1", font=FONT_LABEL).pack(anchor="w")
    tk.Radiobutton(frame_radio, text="Kelvin (K)", variable=chieu_doi_var, 
                   value="CEL_TO_KEL", bg="#ECF0F1", font=FONT_LABEL).pack(anchor="w")

    # Nút bấm (Câu 3)
    btn_calc = tk.Button(root, text="TÍNH TOÁN", command=xu_ly_chuyen_doi,
    bg=COLOR_PRIMARY, fg="white", font=("Segoe UI", 10, "bold"), 
                         width=20, pady=10, relief="flat")
    btn_calc.pack(pady=10)

    # Label kết quả (Câu 4)
    global lbl_hien_thi
    lbl_hien_thi = tk.Label(root, text="---", font=FONT_RESULT, bg="#ECF0F1", fg=COLOR_PRIMARY)
    lbl_hien_thi.pack(pady=20)

    root.mainloop()

if __name__ == "__main__":
    khoi_tao_ung_dung()
