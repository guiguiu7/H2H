# model_loader.py
import os
import sys
import urllib.request
from mediapipe.tasks import python as mp_tasks
from mediapipe.tasks.python import vision

def load_hand_landmarker(model_path="hand_landmarker.task", num_hands=1,
                         detection_conf=0.7, presence_conf=0.7, track_conf=0.7):
    """
    下载并加载 MediaPipe 手部关键点模型
    """
    # 1. 检查并下载模型
    if not os.path.exists(model_path):
        print("⚠️ 未找到模型文件，正在下载...")
        url = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
        try:
            urllib.request.urlretrieve(url, model_path)
            print("✅ 模型下载完成")
        except Exception as e:
            print(f"❌ 模型下载失败: {e}")
            input("按 Enter 键退出...")
            sys.exit(1)

    # 2. 初始化模型配置
    try:
        base_options = mp_tasks.BaseOptions(model_asset_path=model_path)
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=num_hands,
            min_hand_detection_confidence=detection_conf,
            min_hand_presence_confidence=presence_conf,
            min_tracking_confidence=track_conf,
            running_mode=vision.RunningMode.IMAGE
        )
        detector = vision.HandLandmarker.create_from_options(options)
        print("✅ MediaPipe 初始化成功")
        return detector
    except Exception as e:
        print(f"❌ MediaPipe 初始化失败: {e}")
        input("按 Enter 键退出...")
        sys.exit(1)