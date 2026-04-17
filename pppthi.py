import tkinter as tk
from tkinter import messagebox

# Tên tác giả: Nguyễn Lâm Sơn
# Đề bài: Xây dựng ứng dụng Đổi đơn vị nhiệt độ

def chuyen_doi():
    try:
        # Lấy giá trị từ Entry (thông qua IntVar/DoubleVar)
        celsius = input_val.get()
        selected_mode = mode.get()
        
        result_text = ""
        result_value = 0.0
        
        if selected_mode == 1: # Chuyển sang Fahrenheit
            # Công thức: F = C * 9/5 + 32
            result_value = celsius * 9/5 + 32
            result_text = f"{result_value:.2f} °F"
        elif selected_mode == 2: # Chuyển sang Kelvin
            # Công thức: K = C + 273.15
            result_value = celsius + 273.15
            result_text = f"{result_value:.2f} K"
        
        # Cập nhật Label hiển thị kết quả
        lbl_result.config(text=result_text)
        
        # Tiêu chí 3: Label đổi màu đỏ khi nhiệt độ âm, font lớn
        if result_value < 0:
            lbl_result.config(foreground="red")
        else:
            lbl_result.config(foreground="black")
            
    except Exception:
        # Tiêu chí 4: try-except bắt lỗi ValueError và hiển thị messagebox
        messagebox.showerror("Lỗi nhập liệu", "Vui lòng nhập một con số hợp lệ!")

# Khởi tạo cửa sổ chính
root = tk.Tk()
root.title("Ứng dụng Đổi đơn vị nhiệt độ - Nguyễn Việt Hoàng")
root.geometry("400x300")

# Tiêu chí 1: Khai báo đúng StringVar, Int/DoubleVar liên kết với widget
input_val = tk.DoubleVar()
mode = tk.IntVar(value=1) # 1: Fahrenheit, 2: Kelvin

# Giao diện
tk.Label(root, text="Nhập độ C:", font=("Arial", 12)).pack(pady=5)
entry_celsius = tk.Entry(root, textvariable=input_val, font=("Arial", 12))
entry_celsius.pack(pady=5)

tk.Label(root, text="Chọn đơn vị muốn chuyển đổi:", font=("Arial", 10)).pack(pady=5)
# Radiobuttons
tk.Radiobutton(root, text="Sang Fahrenheit (°F)", variable=mode, value=1).pack()
tk.Radiobutton(root, text="Sang Kelvin (K)", variable=mode, value=2).pack()

# Nút chuyển đổi
btn_convert = tk.Button(root, text="Chuyển đổi", command=chuyen_doi, bg="#2196F3", fg="white", font=("Arial", 10, "bold"))
btn_convert.pack(pady=20)

# Label hiển thị kết quả (Font lớn theo tiêu chí 3)
lbl_result = tk.Label(root, text="Kết quả sẽ hiển thị ở đây", font=("Arial", 16, "bold"))
lbl_result.pack(pady=10)

root.mainloop()
