
from tkinter import *

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

# ---------------------------- SAVE PASSWORD ------------------------------- #

def save():

    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    with open("data.txt", 'a') as data_file:
        data_file.write(f"|{website}  |  {email}  |  {password} \n")
        website_entry.delete(0, END)
        email_entry.delete(0, END)
        password_entry.delete(0, END)

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=20, pady=20)

# Logo
# Logo
canvas = Canvas(window, height=200, width=200)
canvas.grid(row=0, column=1)

logo_img = PhotoImage(file="./logo.png")
canvas.create_image(100, 100, image=logo_img)

# Labels
website_label = Label(window, text="Website")
email_label = Label(window, text="Email")
password_label = Label(window, text="Password")

website_label.grid(row=1, column=0)
email_label.grid(row=2, column=0)
password_label.grid(row=3, column=0)

website_label.grid(row=1, column=0, sticky="e")
email_label.grid(row=2, column=0, sticky="e")
password_label.grid(row=3, column=0, sticky="e")

# Entries
website_entry = Entry(window, width=36)
website_entry.grid(row=1, column=1, columnspan=2, sticky="w")

email_entry = Entry(window, width=36)
email_entry.grid(row=2, column=1, columnspan=2, sticky="w")
email_entry.insert(0, "your@email.com")

password_entry = Entry(window, width=21)
password_entry.grid(row=3, column=1, sticky="w")

# Buttons
generate_password_button = Button(
    window,
    text="Generate Password"
)
generate_password_button.grid(row=3, column=2)

add_button = Button(window, text="Add", width=36, command= save)
add_button.grid(row=4, column=1, columnspan=2)

window.mainloop()
