from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image
import random

root = Tk()
root.title("Maths Quiz")
root.geometry("400x550")
root.resizable(0, 0)

# for background image
img = Image.open("bgg.png")
resized_image = img.resize((400, 550))
bg_photo = ImageTk.PhotoImage(resized_image)

difficulty, total_score, current_q, tries_left = 1, 0, 0, 2
first_num, second_num, sign, solution = 0, 0, "+", 0


def switch_to_frame(frame):      #for switching between frames
    frame.tkraise()


# 3 screens frame
home_screen = Frame(root, bg="#0d2b36")
game_screen = Frame(root, bg="#0d2b36")
end_screen = Frame(root, bg="#0d2b36")

home_screen.place(x=0, y=0, width=400, height=550)
game_screen.place(x=0, y=0, width=400, height=550)
end_screen.place(x=0, y=0, width=400, height=550)

# label for each screen
Label(home_screen, image=bg_photo).place(x=0, y=0)
Label(game_screen, image=bg_photo).place(x=0, y=0)
Label(end_screen, image=bg_photo).place(x=0, y=0)


# def functions
def displayMenu():
    global total_score, current_q
    total_score, current_q = 0, 0
    switch_to_frame(home_screen)


def randomInt():
    if difficulty == 1:
        return random.randint(1, 9)
    elif difficulty == 2:
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)


def decideOperation():
    if random.randint(1, 2) == 1:
        return "+"
    else:
        return "-"


def begin_game(selected_level):
    global difficulty
    difficulty = selected_level
    displayProblem()


def displayProblem():
    global current_q, tries_left, first_num, second_num, sign, solution

    if current_q == 10:
        displayResults()
        return

    current_q = current_q + 1
    tries_left = 2
    first_num = randomInt()
    second_num = randomInt()
    sign = decideOperation()

    if sign == "+":
        solution = first_num + second_num
    else:
        solution = first_num - second_num

    q_num_label.configure(text="Question " + str(current_q) + " / 10")
    points_label.configure(text="Points: " + str(total_score))
    equation_label.configure(text=str(first_num) + "  " + sign + "  " + str(second_num) + "  =")
    status_label.configure(text="")
    user_entry.delete(0, END)
    switch_to_frame(game_screen)


def isCorrect(guess, actual):
    if guess == actual:
        if tries_left == 2:
            status_label.configure(text="correct answer +10 points", fg="#4ef037")
        else:
            status_label.configure(text="correct answer on second try +5 points", fg="#4ef037")
        return True
    else:
        if tries_left == 2:
            status_label.configure(text="Nop 1 try left", fg="#ff6b6b")
        else:
            status_label.configure(text="incorrect answer: " + str(actual), fg="#ff6b6b")
        return False


def verify_input():
    global total_score, tries_left

    raw_text = user_entry.get().strip()

    if raw_text[:1] == "-":
        digits_part = raw_text[1:]
    else:
        digits_part = raw_text

    if not digits_part.isdigit():
        messagebox.showerror("Invalid Input", "Please type a whole number.")
        return

    guess = int(raw_text)

    if isCorrect(guess, solution):
        if tries_left == 2:
            total_score = total_score + 10
        else:
            total_score = total_score + 5
        points_label.configure(text="Points: " + str(total_score))
        root.after(1000, displayProblem)
    else:
        if tries_left == 2:
            tries_left = 1
            user_entry.delete(0, END)
        else:
            root.after(1500, displayProblem)


def displayResults():
    if total_score > 90:
        grade = "A+"
    elif total_score >= 80:
        grade = "A"
    elif total_score >= 70:
        grade = "B"
    elif total_score >= 60:
        grade = "C"
    elif total_score >= 50:
        grade = "D"
    else:
        grade = "F"

    result_score_lbl.configure(text="Final Score: " + str(total_score) + " / 100")
    result_grade_lbl.configure(text="Grade: " + grade)
    switch_to_frame(end_screen)

    play_again = messagebox.askyesno("Finished", "Do you want to play another round?")
    if play_again:
        displayMenu()
    else:
        root.destroy()


# main screen or home screen widgets
Label(home_screen, text="MATHS CHALLENGE", bg="white", fg="#e07d20", font=("Arial", 22, "bold")).pack(pady=45)
Label(home_screen, text="SELECT", bg="#0d2b36", fg="white", font=("Arial", 14)).pack(pady=10)

Button(home_screen, text="1. Easy", width=20, bg="white", fg="#dac10b", font=("Arial", 12, "bold"), command=lambda: begin_game(1)).pack(pady=10)
Button(home_screen, text="2. Moderate", width=20, bg="white", fg="orange", font=("Arial", 12, "bold"), command=lambda: begin_game(2)).pack(pady=10)
Button(home_screen, text="3. Advanced", width=20, bg="white", fg="red", font=("Arial", 12, "bold"), command=lambda: begin_game(3)).pack(pady=10)

# second screen or quiz screen widgets
q_num_label = Label(game_screen, text="", bg="#0d2b36", fg="white", font=("Arial", 15, "bold"))
q_num_label.pack(pady=25)

points_label = Label(game_screen, text="", bg="#0d2b36", fg="#f4b41a", font=("Arial", 14, "bold"))
points_label.pack(pady=5)

equation_label = Label(game_screen, text="", bg="#0d2b36", fg="white", font=("Arial", 26, "bold"))
equation_label.pack(pady=35)

user_entry = Entry(game_screen, font=("Arial", 16), width=12, justify="center")
user_entry.pack(pady=10)

Button(game_screen, text="Check Answer", width=16, bg="#f4b41a", fg="black", font=("Arial", 12, "bold"), command=verify_input).pack(pady=15)

status_label = Label(game_screen, text="", bg="#0d2b36", fg="white", font=("Arial", 12, "bold"))
status_label.pack(pady=15)

# last screen or end screen widgets
Label(end_screen, text="ROUND COMPLETE", bg="#0d2b36", fg="#f4b41a", font=("Arial", 22, "bold")).pack(pady=45)

result_score_lbl = Label(end_screen, text="", bg="#0d2b36", fg="white", font=("Arial", 16, "bold"))
result_score_lbl.pack(pady=15)

result_grade_lbl = Label(end_screen, text="", bg="#0d2b36", fg="#4ef037", font=("Arial", 24, "bold"))
result_grade_lbl.pack(pady=15)

Button(end_screen, text="Play Again", width=16, bg="#f4b41a", fg="black", font=("Arial", 12, "bold"), command=displayMenu).pack(pady=15)
Button(end_screen, text="Exit", width=16, bg="#f4b41a", fg="black", font=("Arial", 12, "bold"), command=root.destroy).pack(pady=5)

displayMenu()
root.mainloop()
