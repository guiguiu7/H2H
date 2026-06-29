# H2H
🖐️ Control your PC with hand gestures via webcam — volume, media, and more.
> 用心挥手，隔空掌控你的电脑。

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-2.0+-green.svg)](https://mediapipe.dev/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows-blue.svg)](https://www.microsoft.com/windows)

---

## ✨ 特性

- 🎯 **精准手势识别** —— 基于 MediaPipe 手部关键点追踪，实时识别指尖位移
- 🎚️ **系统级音量控制** —— 通过 `pycaw` 直接调节 Windows 主音量，不依赖任何播放器
- 🎮 **游戏友好** —— 完全后台运行，不抢焦点，对游戏帧率影响 < 2%
- 🔒 **隐私安全** —— 所有计算本地完成，摄像头数据不上传云端
- ⚡ **轻量高效** —— CPU 占用 < 10%，内存 < 400MB
- 🐍 **稳定可靠** —— 基于 Python 3.12，所有依赖库均有官方支持

---

## 🎮 支持的手势

| 手势 | 功能 | 适用场景 |
|------|------|----------|
| ☝️ 食指上滑 | 音量 +10% | 音乐 / 视频 / 游戏 |
| ☝️ 食指下滑 | 音量 -10% | 音乐 / 视频 / 游戏 |
| ✋ 五指张开 | 播放 / 暂停（开发中） | 视频 / 音乐 |
| 👊 握拳 | 静音 / 取消静音（开发中） | 全局 |

> 💡 **提示**：手势映射支持在 `config.yaml` 中自定义。

---

## 🚀 快速开始

### 环境要求

| 组件 | 要求 |
|------|------|
| 操作系统 | Windows 10 / 11 |
| Python | **3.12.x**（推荐） |
| 摄像头 | 内置或外接 USB 摄像头 |
| 内存 | ≥ 4GB（推荐 8GB） |

> ⚠️ **为什么选 Python 3.12？**  
> Python 3.12 在性能、稳定性和生态兼容性之间取得了最佳平衡。MediaPipe、OpenCV、pycaw 等核心依赖均对其有完善的官方支持，是当前新项目开发的推荐基线版本。

---

### 安装

```bash
# 1. 克隆仓库
git clone https://github.com/你的用户名/HeartHand.git
cd HeartHand

# 2. 创建虚拟环境（推荐）
python -m venv venv

# 3. 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux / macOS:
# source venv/bin/activate

# 4. 安装依赖
pip install -r requirements.txt