# camera_utils.py
import cv2
import sys


def open_camera(camera_id=0, width=640, height=480):
    """
    打开摄像头并配置分辨率
    """
    # 尝试使用 DSHOW (Windows 下更稳定)
    print("正在打开摄像头...")
    cap = cv2.VideoCapture(camera_id, cv2.CAP_DSHOW)

    if not cap.isOpened():
        # 如果 DSHOW 失败，尝试默认方式
        cap = cv2.VideoCapture(camera_id)
        if not cap.isOpened():
            print("❌ 无法打开摄像头，请检查设备连接")
            input("按 Enter 键退出...")
            sys.exit(1)

    # 设置分辨率
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

    # 获取实际分辨率
    actual_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    actual_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    print(f"✅ 摄像头打开成功 ({actual_width}x{actual_height})")

    return cap, actual_width, actual_height