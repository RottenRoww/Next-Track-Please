import keyboard
import pyautogui

next = "ctrl + alt + 3"
previous = "ctrl + alt + 1"
pauseorresume = "ctrl + alt + "

print(
    f"""-----Welcome to NTP(0.1)-----
    Your keyconfigs currently are as followed
    Next Track - {next}
    Previous Track - {previous}
    Pause/Resume - {pauseorresume}
    to change any input do '/r (key combination)' """
    )

keyboard.add_hotkey(next, lambda: pyautogui.press("nexttrack"))
keyboard.add_hotkey(previous, lambda: pyautogui.press("prevtrack"))
keyboard.add_hotkey(pauseorresume, lambda: pyautogui.press("playpause"))

print("Waiting for Keybord Input")

keyboard.wait()