import time
import pyautogui
import tkinter as tk

def screenshot():
    # time.sleep(5)
    # img = pyautogui.screenshot('test.png')
    # img.show()
    #for overridden the image problem solution is:-
    name = int(round(time.time() * 1000))
    name = 'C:/Users/LENOVO/OneDrive/Documents/PYTHON/screenshot data/{}.png'.format(name)
    time.sleep(5)
    img = pyautogui.screenshot(name)
    img.show()
    
    
#screenshot()

#GUI solution to take screenshot
root = tk.Tk()
frame = tk.Frame(root)
frame.pack()

button = tk.Button(
    frame,
    text = "Take screenshot",
    command=screenshot
)

button.pack(side=tk.LEFT)

close = tk.Button(
    frame,
    text = "Quit",
    command=quit
)
close.pack(side=tk.LEFT)

root.mainloop()