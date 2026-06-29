# volume_controller.py
import sys
from pycaw.pycaw import AudioUtilities

# ============ 内部状态变量 ============
_volume_interface = None
_is_initialized = False

# ============ 1. 初始化音量控制 ============
def init_volume_control(exit_on_fail=True):
    global _volume_interface, _is_initialized
    try:
        devices = AudioUtilities.GetSpeakers()
        _volume_interface = devices.EndpointVolume
        # 测试读取一下，确保接口没问题
        current_scalar = _volume_interface.GetMasterVolumeLevelScalar()
        _is_initialized = True
        print(f"✅ 音量控制初始化成功 | 当前音量: {int(current_scalar * 100)}%")
        return True
    except Exception as e:
        _is_initialized = False
        print(f"❌ 音量控制初始化失败: {e}")
        if exit_on_fail:
            input("按 Enter 键退出...")
            sys.exit(1)
        return False

# ============ 2. 提供给外部调用的函数 ============

def get_volume():
    """获取当前音量 (0-100)"""
    if not _is_initialized:
        return 0
    try:
        return int(_volume_interface.GetMasterVolumeLevelScalar() * 100)
    except Exception:
        return 0

def adjust_volume(delta_percent):
    """
    调整音量
    :param delta_percent: 正数增加，负数减少 (例如 +5 增加5%)
    """
    if not _is_initialized:
        print("⚠️ 音量控制未初始化，无法调节")
        return
    try:
        current = _volume_interface.GetMasterVolumeLevelScalar()
        new_val = max(0.0, min(1.0, current + (delta_percent / 100.0)))
        _volume_interface.SetMasterVolumeLevelScalar(new_val, None)
        print(f"🔊 音量: {int(new_val * 100)}%")
    except Exception as e:
        print(f"⚠️ 音量调节失败: {e}")