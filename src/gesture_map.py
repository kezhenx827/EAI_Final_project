# 將手勢分類編號對應到操作動作
import pyautogui # 模擬鍵盤和滑鼠操作

gesture_class_to_action = {
    0: "play_pause",
    1: "next_video",
    2: "scroll_up",
    3: "scroll_down",
    4: "volume_up",
    5: "volume_down",
    6: "mute",
    7: "click",
}

action_to_keyboard = {
    "play_pause": lambda: pyautogui.press("space"),
    "next_video": lambda: pyautogui.press("right"),
    "scroll_up": lambda: pyautogui.scroll(300),
    # ...
}

