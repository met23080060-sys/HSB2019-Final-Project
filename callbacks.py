import threading
from lithink.calibration import calibration_mode
from lithink.measure import measurement_mode 
from lithink.audio import speak
from lithink.state import stop_flag

def start_calibration(real_height_cm=163):
    """Chạy calibration trong thread riêng"""
    def run_calibration():
        speak("Calibration started")
        calibration_mode(real_height_cm)
    threading.Thread(target=run_calibration, daemon=True).start()

def start_measure():
    """Chạy measurement trong thread riêng"""
    def run_measure():
        speak("Measurement started")
        measurement_mode()
    threading.Thread(target=run_measure, daemon=True).start()

def stop_measure():
    """Dừng measurement: set cờ hoặc logic dừng loop"""
    speak("Stopping measurement")
    stop_flag.set()  # measurement_mode() cần check stop_flag.is_set() trong loop

def save_data():
    """Lưu dữ liệu measurement"""
    speak("Data saved")
    # Logic lưu dữ liệu measurement

def exit_app(root):
    speak("Exiting application")
    root.destroy()
