from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image

root = Tk()
root.title("Student Manager")
root.geometry("920x640")
root.resizable(0, 0)

# for background image
bg_img = Image.open("bgg.png").resize((920, 640))
bg_photo = ImageTk.PhotoImage(bg_img)
Label(root, image=bg_photo).place(x=0, y=0)

DATA_FILE = "studentMarks.txt"     #students mark file

# for storing student records
codes = []
names = []
cw1_list = []
cw2_list = []
cw3_list = []
exam_list = []

mode = "new"
selected_index = -1


# gui and widgets
top_panel = Frame(root, bg="#2b1224")
top_panel.place(x=20, y=15, width=880, height=135)

Label(top_panel, text="STUDENT RECORDS MANAGER", bg="#2b1224", fg="#f3c623", font=("Arial", 16, "bold")).place(x=15, y=10)

Label(top_panel, text="search Name or id:", bg="#2b1224", fg="white", font=("Arial", 10, "bold")).place(x=520, y=14)
query_entry = Entry(top_panel, font=("Arial", 11), width=24)
query_entry.place(x=650, y=12)

# where students name and details are displayed and also scroll bar 

display_frame = Frame(root, bg="#1f0c1a")
display_frame.place(x=20, y=160, width=880, height=405)

txtarea = Text(display_frame, font=("Courier", 11), bg="#1f0c1a", fg="white")
txtarea.place(x=10, y=10, width=840, height=385)

scrollV = Scrollbar(display_frame, orient="vertical")
scrollV.place(x=852, y=10, height=385)
scrollV.config(command=txtarea.yview)
txtarea.config(yscrollcommand=scrollV.set)

#  this frame is for adding or updating records

editor_frame = Frame(root, bg="#1f0c1a")
editor_frame.place(x=20, y=160, width=880, height=405)

editor_heading = Label(editor_frame, text="Add Student", bg="#1f0c1a", fg="#f3c623", font=("Arial", 16, "bold"))
editor_heading.grid(row=0, column=0, columnspan=2, padx=25, pady=15, sticky=W)

Label(editor_frame, text="Student ID (1000 - 9999):", bg="#1f0c1a", fg="white", font=("Arial", 11)).grid(row=1, column=0, padx=25, pady=8, sticky=W)
id_box = Entry(editor_frame, font=("Arial", 11), width=28)
id_box.grid(row=1, column=1, pady=8)

Label(editor_frame, text="Full Name:", bg="#1f0c1a", fg="white", font=("Arial", 11)).grid(row=2, column=0, padx=25, pady=8, sticky=W)
name_box = Entry(editor_frame, font=("Arial", 11), width=28)
name_box.grid(row=2, column=1, pady=8)

Label(editor_frame, text="Coursework 1 (0 - 20):", bg="#1f0c1a", fg="white", font=("Arial", 11)).grid(row=3, column=0, padx=25, pady=8, sticky=W)
c1_box = Entry(editor_frame, font=("Arial", 11), width=28)
c1_box.grid(row=3, column=1, pady=8)

Label(editor_frame, text="Coursework 2 (0 - 20):", bg="#1f0c1a", fg="white", font=("Arial", 11)).grid(row=4, column=0, padx=25, pady=8, sticky=W)
c2_box = Entry(editor_frame, font=("Arial", 11), width=28)
c2_box.grid(row=4, column=1, pady=8)

Label(editor_frame, text="Coursework 3 (0 - 20):", bg="#1f0c1a", fg="white", font=("Arial", 11)).grid(row=5, column=0, padx=25, pady=8, sticky=W)
c3_box = Entry(editor_frame, font=("Arial", 11), width=28)
c3_box.grid(row=5, column=1, pady=8)

Label(editor_frame, text="Exam Mark (0 - 100):", bg="#1f0c1a", fg="white", font=("Arial", 11)).grid(row=6, column=0, padx=25, pady=8, sticky=W)
exam_box = Entry(editor_frame, font=("Arial", 11), width=28)
exam_box.grid(row=6, column=1, pady=8)

# sorting out field control bar

bottom_bar = Frame(root, bg="#2b1224")
bottom_bar.place(x=20, y=575, width=880, height=50)

sort_field = IntVar()
sort_dir = IntVar()
sort_field.set(1)
sort_dir.set(1)

Label(bottom_bar, text="sorting out field:", bg="#2b1224", fg="#f3c623", font=("Arial", 10, "bold")).pack(side=LEFT, padx=10)
Radiobutton(bottom_bar, text="Name", variable=sort_field, value=1, bg="#2b1224", fg="white", selectcolor="#2b1224").pack(side=LEFT, padx=5)
Radiobutton(bottom_bar, text="ID", variable=sort_field, value=2, bg="#2b1224", fg="white", selectcolor="#2b1224").pack(side=LEFT, padx=5)
Radiobutton(bottom_bar, text="Percentage", variable=sort_field, value=3, bg="#2b1224", fg="white", selectcolor="#2b1224").pack(side=LEFT, padx=5)

Label(bottom_bar, text="   Direction:", bg="#2b1224", fg="#f3c623", font=("Arial", 10, "bold")).pack(side=LEFT, padx=10)
Radiobutton(bottom_bar, text="Ascending", variable=sort_dir, value=1, bg="#2b1224", fg="white", selectcolor="#2b1224").pack(side=LEFT, padx=5)
Radiobutton(bottom_bar, text="Descending", variable=sort_dir, value=2, bg="#2b1224", fg="white", selectcolor="#2b1224").pack(side=LEFT, padx=5)


# for reading the file and saving it after use
def read_data():
    codes.clear()
    names.clear()
    cw1_list.clear()
    cw2_list.clear()
    cw3_list.clear()
    exam_list.clear()

    with open(DATA_FILE) as file_handler:
        lines = file_handler.readlines()

    for line in lines[1:]:
        line = line.strip()
        if line != "":
            parts = line.split(",")
            codes.append(int(parts[0]))
            names.append(parts[1])
            cw1_list.append(int(parts[2]))
            cw2_list.append(int(parts[3]))
            cw3_list.append(int(parts[4]))
            exam_list.append(int(parts[5]))



def write_data():
    with open(DATA_FILE, "w") as file_handler:
        file_handler.write(str(len(codes)) + "\n")
        for i in range(len(codes)):
            row = str(codes[i]) + "," + names[i] + "," + str(cw1_list[i]) + "," + str(cw2_list[i]) + "," + str(cw3_list[i]) + "," + str(exam_list[i]) + "\n"
            file_handler.write(row)


# this helps in calculations 

def calc_cw(i):
    return cw1_list[i] + cw2_list[i] + cw3_list[i]


def calc_total(i):
    return calc_cw(i) + exam_list[i]


def calc_percent(i):
    return round(calc_total(i) / 160 * 100, 1)


def calc_grade(pct):
    if pct >= 70:
        return "A"
    elif pct >= 60:
        return "B"
    elif pct >= 50:
        return "C"
    elif pct >= 40:
        return "D"
    else:
        return "F"


def format_one(i):
    pct = calc_percent(i)
    info = "Student Name: " + names[i] + "\n"
    info = info + "Student Number: " + str(codes[i]) + "\n"
    info = info + "Total Coursework Mark: " + str(calc_cw(i)) + " / 60\n"
    info = info + "Exam Mark: " + str(exam_list[i]) + " / 100\n"
    info = info + "Overall Percentage: " + str(pct) + "%\n"
    info = info + "Grade: " + calc_grade(pct) + "\n\n"
    return info


def update_screen(content):
    txtarea.delete("1.0", END)
    txtarea.insert(END, content)
    display_frame.tkraise()


def search_index(text):
    for i in range(len(codes)):
        if text == str(codes[i]) or text.lower() == names[i].lower():
            return i
    for i in range(len(codes)):
        if text.lower() in names[i].lower():
            return i
    return -1


# for menu

def show_all_students():
    if len(codes) == 0:
        messagebox.showinfo("No Data", "No student records available.")
        return

    output = ""
    sum_pct = 0
    for i in range(len(codes)):
        output = output + format_one(i)
        sum_pct = sum_pct + calc_percent(i)

    avg = round(sum_pct / len(codes), 1)
    output = output + "Total Students: " + str(len(codes)) + "\n"
    output = output + "Class Average Percentage: " + str(avg) + "%\n"
    update_screen(output)


def show_single_student():
    q = query_entry.get().strip()
    if q == "":
        messagebox.showwarning("Input Needed", "Please enter a student name or number.")
        return
    idx = search_index(q)
    if idx == -1:
        messagebox.showerror("Not Found", "No matching student record found.")
        return
    update_screen(format_one(idx))


def show_top_student():
    if len(codes) == 0:
        return
    max_mark = calc_total(0)
    for i in range(len(codes)):
        if calc_total(i) > max_mark:
            max_mark = calc_total(i)

    output = "Highest Scoring Student(s):\n\n"
    for i in range(len(codes)):
        if calc_total(i) == max_mark:
            output = output + format_one(i)
    update_screen(output)


def show_bottom_student():
    if len(codes) == 0:
        return
    min_mark = calc_total(0)
    for i in range(len(codes)):
        if calc_total(i) < min_mark:
            min_mark = calc_total(i)

    output = "Lowest Scoring Student(s):\n\n"
    for i in range(len(codes)):
        if calc_total(i) == min_mark:
            output = output + format_one(i)
    update_screen(output)


def sort_students():
    if len(codes) == 0:
        return

    values = []
    for i in range(len(codes)):
        if sort_field.get() == 1:
            values.append(names[i].lower())
        elif sort_field.get() == 2:
            values.append(codes[i])
        else:
            values.append(calc_percent(i))

    if sort_dir.get() == 1:
        values.sort()
    else:
        values.sort(reverse=True)

    output = ""
    sum_pct = 0
    used = []
    for v in values:
        for i in range(len(codes)):
            if i not in used:
                if sort_field.get() == 1:
                    item = names[i].lower()
                elif sort_field.get() == 2:
                    item = codes[i]
                else:
                    item = calc_percent(i)

                if item == v:
                    output = output + format_one(i)
                    sum_pct = sum_pct + calc_percent(i)
                    used.append(i)
                    break

    avg = round(sum_pct / len(codes), 1)
    output = output + "Total Students: " + str(len(codes)) + "\n"
    output = output + "Class Average Percentage: " + str(avg) + "%\n"
    update_screen(output)


def remove_student():
    q = query_entry.get().strip()
    if q == "":
        messagebox.showwarning("Input Needed", "Please enter a student name or number.")
        return
    idx = search_index(q)
    if idx == -1:
        messagebox.showerror("Not Found", "No matching student record found.")
        return

    student_name = names[idx]
    confirm = messagebox.askyesno("Confirm Delete", "Delete record for " + student_name + "?")
    if confirm:
        del codes[idx]
        del names[idx]
        del cw1_list[idx]
        del cw2_list[idx]
        del cw3_list[idx]
        del exam_list[idx]
        write_data()
        messagebox.showinfo("Deleted", student_name + " has been removed.")
        show_all_students()


def open_new_form():
    global mode
    mode = "new"
    id_box.delete(0, END)
    name_box.delete(0, END)
    c1_box.delete(0, END)
    c2_box.delete(0, END)
    c3_box.delete(0, END)
    exam_box.delete(0, END)
    editor_heading.config(text="Add New Student Record")
    editor_frame.tkraise()


def open_edit_form():
    global mode, selected_index
    q = query_entry.get().strip()
    if q == "":
        messagebox.showwarning("Input Needed", "Enter a student name or number first.")
        return
    idx = search_index(q)
    if idx == -1:
        messagebox.showerror("Not Found", "No matching student record found.")
        return

    mode = "edit"
    selected_index = idx

    id_box.delete(0, END)
    name_box.delete(0, END)
    c1_box.delete(0, END)
    c2_box.delete(0, END)
    c3_box.delete(0, END)
    exam_box.delete(0, END)

    id_box.insert(0, str(codes[idx]))
    name_box.insert(0, names[idx])
    c1_box.insert(0, str(cw1_list[idx]))
    c2_box.insert(0, str(cw2_list[idx]))
    c3_box.insert(0, str(cw3_list[idx]))
    exam_box.insert(0, str(exam_list[idx]))

    editor_heading.config(text="Edit Record: " + names[idx])
    editor_frame.tkraise()


def check_range(val_str, min_val, max_val):
    if val_str.isdigit():
        num = int(val_str)
        if num >= min_val and num <= max_val:
            return True
    return False


def submit_student():
    s_id = id_box.get().strip()
    s_name = name_box.get().strip()
    m1 = c1_box.get().strip()
    m2 = c2_box.get().strip()
    m3 = c3_box.get().strip()
    ex = exam_box.get().strip()

    if not check_range(s_id, 1000, 9999):
        messagebox.showerror("Error", "Student ID must be between 1000 and 9999.")
        return
    if s_name == "" or "," in s_name:
        messagebox.showerror("Error", "Enter a valid name without commas.")
        return
    if not check_range(m1, 0, 20) or not check_range(m2, 0, 20) or not check_range(m3, 0, 20):
        messagebox.showerror("Error", "Coursework marks must be between 0 and 20.")
        return
    if not check_range(ex, 0, 100):
        messagebox.showerror("Error", "Exam mark must be between 0 and 100.")
        return

    num_id = int(s_id)
    for i in range(len(codes)):
        if codes[i] == num_id:
            if mode == "new" or i != selected_index:
                messagebox.showerror("Error", "Student ID already exists.")
                return

    if mode == "new":
        codes.append(num_id)
        names.append(s_name)
        cw1_list.append(int(m1))
        cw2_list.append(int(m2))
        cw3_list.append(int(m3))
        exam_list.append(int(ex))
        messagebox.showinfo("Saved", s_name + " has been added.")
    else:
        codes[selected_index] = num_id
        names[selected_index] = s_name
        cw1_list[selected_index] = int(m1)
        cw2_list[selected_index] = int(m2)
        cw3_list[selected_index] = int(m3)
        exam_list[selected_index] = int(ex)
        messagebox.showinfo("Updated", s_name + " has been updated.")

    write_data()
    show_all_students()


# top buttons menu and buttons
Button(top_panel, text="1. View All", width=18, bg="#f3c623", fg="black", font=("Arial", 10, "bold"), command=show_all_students).place(x=15, y=50)
Button(top_panel, text="2. View Individual", width=18, bg="#f3c623", fg="black", font=("Arial", 10, "bold"), command=show_single_student).place(x=230, y=50)
Button(top_panel, text="3. Highest Score", width=18, bg="#f3c623", fg="black", font=("Arial", 10, "bold"), command=show_top_student).place(x=445, y=50)
Button(top_panel, text="4. Lowest Score", width=18, bg="#f3c623", fg="black", font=("Arial", 10, "bold"), command=show_bottom_student).place(x=660, y=50)

Button(top_panel, text="5. Sort Records", width=18, bg="#f3c623", fg="black", font=("Arial", 10, "bold"), command=sort_students).place(x=15, y=90)
Button(top_panel, text="6. Add Student", width=18, bg="#f3c623", fg="black", font=("Arial", 10, "bold"), command=open_new_form).place(x=230, y=90)
Button(top_panel, text="7. Delete Student", width=18, bg="#f3c623", fg="black", font=("Arial", 10, "bold"), command=remove_student).place(x=445, y=90)
Button(top_panel, text="8. Update Student", width=18, bg="#f3c623", fg="black", font=("Arial", 10, "bold"), command=open_edit_form).place(x=660, y=90)

# for saving record or to cancel it
Button(editor_frame, text="Save Record", width=16, bg="#f3c623", fg="black", font=("Arial", 11, "bold"), command=submit_student).grid(row=7, column=0, padx=25, pady=20)
Button(editor_frame, text="Cancel", width=16, bg="#f3c623", fg="black", font=("Arial", 11, "bold"), command=show_all_students).grid(row=7, column=1, pady=20)


read_data()
show_all_students()
root.mainloop()
