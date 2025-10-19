import cv2

def open_camera(index=0):
    """Mở camera theo index"""
    cap = cv2.VideoCapture(index)
    if not cap.isOpened():
        raise RuntimeError("Cannot open camera.")
    return cap

def read_frame(cap):
    """Đọc 1 khung hình"""
    ret, frame = cap.read()
    if not ret:
        return None
    return frame

def release_camera(cap):
    """Giải phóng camera"""
    cap.release()
    cv2.destroyAllWindows()
