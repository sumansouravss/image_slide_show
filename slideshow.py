from itertools import cycle
from PIL import Image , ImageTk
import time
import tkinter as tk

root = tk.Tk()
root.title("Image Slideshow Viewer")

#List of images to display in the slideshow
image_path =[
  r"C:\Users\Admin\OneDrive\Pictures\GalaryImage\GalaryImage1.jpg",
  r"C:\Users\Admin\OneDrive\Pictures\GalaryImage\GalaryImage1.jpg",
  r"c:\Users\Admin\OneDrive\Pictures\GalaryImage\GalaryImage3.jpg",
  r"C:\Users\Admin\OneDrive\Pictures\GalaryImage\GalaryImage6.jpg",
  r"C:\Users\Admin\OneDrive\Pictures\GalaryImage\GalaryImage11.jpg",
  r"C:\Users\Admin\OneDrive\Pictures\GalaryImage\GalaryImage9.png",
  r"C:\Users\Admin\OneDrive\Pictures\GalaryImage\GalaryImage4.jpg",
]

#Resize the images to fit the window
image_size =(1080,1080)
images=[Image.open(path).resize(image_size)for path in image_path]
photo_images=[ImageTk.PhotoImage(image)for image in images]

label = tk.Label(root)
label.pack()

def update_image():
  for photo_image in cycle(photo_images):
    label.config(image=photo_image)
    label.update()
    time.sleep(3)

slideshow = cycle(photo_images)

def start_slideshow():
  for _ in range(len(image_path)):
    update_image()

play_button = tk.Button(root, text="Start Slideshow", command=start_slideshow)
play_button.pack()

root.mainloop()