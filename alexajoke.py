from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image
import random

root = Tk()
root.title("Alexa Joke")
root.geometry("420x520")
root.resizable(0, 0)

# for background image
bg_img = Image.open("bgg.png").resize((420, 520))
bg_photo = ImageTk.PhotoImage(bg_img)

bg_label = Label(root, image=bg_photo)
bg_label.place(x=0, y=0)

# this is for reading the jokes from the file 
setups = []
punchlines = []

with open("randomJokes.txt") as file_handler:
    lines = file_handler.readlines()

for line in lines:
    line = line.strip()
    if "?" in line:
        parts = line.split("?")
        setups.append(parts[0] + "?")
        punchlines.append(parts[1])

selected_index = -1


def get_new_joke():
    global selected_index
    new_index = random.randint(0, len(setups) - 1)
    while new_index == selected_index and len(setups) > 1:
        new_index = random.randint(0, len(setups) - 1)
    selected_index = new_index
    setup_box.configure(text=setups[selected_index])
    punchline_box.configure(text="")


def reveal_punchline():
    if selected_index == -1:
        messagebox.showinfo("No Joke Yet", "Click 'Alexa tell me a Joke' first!")
    else:
        punchline_box.configure(text=punchlines[selected_index])


# widgets for everything
Label(root, text="ALEXA JOKE TELLER", bg="#ffffff", fg="#ee900d", font=("Arial", 20, "bold")).pack(pady=25)

Button(root, text="Alexa tell me a Joke", width=22, bg="#64ffda", fg="black", font=("Arial", 12, "bold"), command=get_new_joke).pack(pady=10)

setup_box = Label(root, text="", bg="#fc7a00", fg="white", font=("Arial", 18), wraplength=340, width=34, height=4)
setup_box.pack(pady=20)

punchline_box = Label(root, text="", bg="#fc7a00", fg="#ffd166", font=("Arial", 15, "bold"), wraplength=340, width=34, height=3)
punchline_box.pack(pady=10)

Button(root, text="Show Punchline", width=22, bg="#64ffda", fg="black", font=("Arial", 12, "bold"), command=reveal_punchline).pack(pady=8)
Button(root, text="Next Joke", width=22, bg="#64ffda", fg="black", font=("Arial", 12, "bold"), command=get_new_joke).pack(pady=8)
Button(root, text="Quit", width=22, bg="#64ffda", fg="black", font=("Arial", 12, "bold"), command=root.destroy).pack(pady=8)

root.mainloop()