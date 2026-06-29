"""
HeartHand - 手势音量控制（防误触优化版）
功能：食指上滑 → 音量+5%，食指下滑 → 音量-5%
按 Q 或 ESC 退出
"""

import cv2
import mediapipe as mp
from core.model_loader import load_hand_landmarker
from core.camera_utils import open_camera
from core.volume_controller import init_volume_control, get_volume, adjust_volume
import time

# ============ 1. 初始化音量控制 ============
device = init_volume_control()

# ============ 2. 初始化 MediaPipe ============
detector = load_hand_landmarker()

# ============ 3. 初始化摄像头 ============
cap, actual_width, actual_height = open_camera(width=640, height=480)

# ============ 4. 手势状态（防误触参数） ============
prev_y = None
cooldown = 0
COOLDOWN_FRAMES = 8  # 增加冷却帧数，防止连续触发

# 防误触参数
STABLE_FRAMES_REQUIRED = 5   # 手需要稳定出现5帧后才开始追踪
MIN_MOVEMENT_THRESHOLD = 0.05  # 增大位移阈值（原来0.03），减少抖动误触
hand_stable_counter = 0        # 手稳定出现的帧数计数器

# 指尖历史记录（用于平滑）
tip_history = []
HISTORY_SIZE = 5  # 取最近5帧的平均值

print("=" * 50)
print("🎮 控制说明:")
print("   手指必须在画面中稳定出现 5 帧后才生效")
print("   食指上滑 → 音量 +5%")
print("   食指下滑 → 音量 -5%")
print("   Q 或 ESC → 退出")
print("=" * 50)

# ============ 5. 主循环 ============
fps = 0
fps_timer = time.time()
frame_count = 0
last_action_time = 0.0
ACTION_COOLDOWN_SECONDS = 2.0
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1
    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    # 转换格式
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

    # 执行检测
    detection_result = detector.detect(mp_image)

    # 获取食指指尖坐标
    tip_y = None
    hand_detected = False

    if detection_result.hand_landmarks:
        for hand_landmarks in detection_result.hand_landmarks:
            if len(hand_landmarks) > 8:
                hand_detected = True
                tip = hand_landmarks[8]
                tip_y = tip.y
                cx, cy = int(tip.x * w), int(tip.y * h)

                # 绘制手部关键点
                for idx, landmark in enumerate(hand_landmarks):
                    x, y = int(landmark.x * w), int(landmark.y * h)
                    cv2.circle(frame, (x, y), 2, (0, 255, 0), -1)

                # 在指尖画红圈
                cv2.circle(frame, (cx, cy), 12, (0, 0, 255), -1)
                cv2.circle(frame, (cx, cy), 15, (0, 0, 255), 2)

    # ============ 防误触逻辑 ============
    current_time = time.time()  # 获取当前时间戳

    if hand_detected:
        hand_stable_counter += 1
    else:
        hand_stable_counter = 0
        prev_y = None
        tip_history = []

    # 只有当手稳定出现足够多帧后，才启用追踪
    if hand_stable_counter >= STABLE_FRAMES_REQUIRED and tip_y is not None:
        # 将指尖坐标加入历史记录
        tip_history.append(tip_y)
        if len(tip_history) > HISTORY_SIZE:
            tip_history.pop(0)

        # 使用历史平均值作为当前指尖位置（平滑处理）
        smoothed_tip_y = sum(tip_history) / len(tip_history)

        # 判断手势（使用平滑后的值）
        # 重点修改：判断当前时间是否已经超过冷却期 (过去时间 > 1秒)
        if prev_y is not None and (current_time - last_action_time) > ACTION_COOLDOWN_SECONDS:
            delta = prev_y - smoothed_tip_y
            # 使用更大的阈值，减少误触
            if delta > MIN_MOVEMENT_THRESHOLD:
                adjust_volume(5)
                last_action_time = current_time  # 触发动作，重置冷却时间
                print("👆 上滑")
            elif delta < -MIN_MOVEMENT_THRESHOLD:
                adjust_volume(-5)
                last_action_time = current_time  # 触发动作，重置冷却时间
                print("👇 下滑")

        prev_y = smoothed_tip_y
    else:
        # 手未稳定时，重置追踪状态
        if not hand_detected:
            prev_y = None

    # ============ 显示状态信息 ============
    # 显示音量
    try:
        vol = int(get_volume())
        cv2.putText(frame, f"Volume: {vol}%", (10, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    except:
        pass

    # 显示手部状态
    status_text = f"Hand: {'Stable' if hand_stable_counter >= STABLE_FRAMES_REQUIRED else 'Detecting...'}"
    cv2.putText(frame, status_text, (10, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)

    # 显示稳定计数器
    cv2.putText(frame, f"Stable frames: {hand_stable_counter}/{STABLE_FRAMES_REQUIRED}",
                (10, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)

    # 重点修改：在屏幕上显示当前的倒计时 (可选，方便调试看效果)
    remaining_cooldown = max(0.0, ACTION_COOLDOWN_SECONDS - (current_time - last_action_time))
    if remaining_cooldown > 0:
        cv2.putText(frame, f"Wait: {remaining_cooldown:.1f}s", (10, 140),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)

    cv2.putText(frame, "Swipe up/down | Q/ESC to quit", (10, actual_height - 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)

    # FPS
    if frame_count % 30 == 0:
        fps = 30 / (time.time() - fps_timer)
        fps_timer = time.time()
    cv2.putText(frame, f"FPS: {fps:.1f}", (actual_width - 120, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)

    cv2.imshow("H2H", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q') or key == 27:
        break

cap.release()
cv2.destroyAllWindows()
print("👋 已退出")