
from lithink.gui import HeightApp
from lithink import callbacks
from lithink.audio import *
from lithink.camera import *
from lithink.calibration import calibration_mode
from lithink.measure import measurement_mode

def main():
    def start_all():
        callbacks.start_calibration()
        callbacks.start_measure()
    
    app = HeightApp(
        start_cb=start_all,
        stop_cb=callbacks.stop_measure,
        save_cb=callbacks.save_data,
        exit_cb=lambda: callbacks.exit_app(app.root)
    )
    app.run()

if __name__ == "__main__":
    main()



#final/
#│
#├── audio.py              # Xử lý âm thanh và giọng nói
#├── camera.py             # Mở, đọc, giải phóng camera
#├── calibration.py        # Chế độ hiệu chuẩn
#├── measure.py            # Chế độ đo chiều cao
#├── callbacks.py          # Hàm callback (chạy thread)
#├── gui.py                # Giao diện Tkinter
#├── final.py              # File chạy chính
#└── __init__.py           # Có thể để trống
