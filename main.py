from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json

# ------------------------------- PASSWORD GENEREATOR ------------------------------ #
def generated_password():
    letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
    numbers = ['1','2','3','4','5','6','7','8','9','0']
    symbols = ['!','@','#','$','%','^','&','*','(',')']

    # (<-- IMPROVEMENT) More efficient way to generate the password list
    password_letters = [random.choice(letters) for _ in range(random.randint(8, 10))]
    password_symbols = [random.choice(symbols) for _ in range(random.randint(2, 4))]
    password_numbers = [random.choice(numbers) for _ in range(random.randint(2, 4))]

    list_password = password_letters + password_symbols + password_numbers
    random.shuffle(list_password)
    
    password = "".join(list_password)

    password_input.delete(0, END) # (<-- FIX) Clear the entry field before inserting
    password_input.insert(0, password)
    pyperclip.copy(password)


# ---------------------------------- SAVE PASSWORD --------------------------------- #
def save():
    website = website_input.get()
    email = email_input.get()
    password = password_input.get()
    new_data = {
        website: {
            "email": email,
            "password": password,
        }
    }

    # (<-- FIX) Check all three fields for empty strings
    if len(website) == 0 or len(password) == 0 or len(email) == 0:
        messagebox.showerror(title="Oops", message="Please don't leave any field empty!")
        return # Stop the function from proceeding

    # (<-- FIX) Confirmation logic is now cleaner and works correctly
    is_ok = messagebox.askokcancel(title=website, message=f"These are the details entered: \nEmail: {email}\nPassword: {password}\nIs it ok to save?")
    
    if is_ok:
        try:
            with open("password.json", "r") as file:
                # Read old data
                data = json.load(file)
        except FileNotFoundError:
            # If file doesn't exist, create it and save the new data
            with open("password.json", "w") as file:
                json.dump(new_data, file, indent=4)
        else:
            # Update old data with new data
            data.update(new_data)
            with open("password.json", "w") as file:
                # Saving updated data
                json.dump(data, file, indent=4)
        finally:
            # (<-- FIX) Clear fields only after a successful save
            website_input.delete(0, END)
            password_input.delete(0, END)


# ---------------------------------- FIND PASSWORD --------------------------------- #
def find_password():
    website = website_input.get()
    try: # (<-- FIX) Handle case where the JSON file doesn't exist yet
        with open("password.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        messagebox.showerror(title="Error", message="No Data File Found.")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title=website, message=f"Email : {email}\nPassword : {password}")
        else:
            # (<-- FIX) Give user feedback if website is not found
            messagebox.showinfo(title="Error", message=f"No details for {website} exists.")
    

# ------------------------------------- UI SETUP ----------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50) # Increased padding for better look

canvas = Canvas(width=200, height=200, highlightthickness=0)
# (<-- FIX) Assumes logo.png is in the same directory as the script
# If your logo.png is in a sub-folder, make sure the path is correct.
try:
    photo = PhotoImage(file="logo.png")
    canvas.create_image(100, 100, image=photo)
except TclError: # Handle case where logo.png is missing
    pass # If logo is missing, just don't display it
canvas.grid(row=0, column=1)


website_label = Label(text="Website:")
website_label.grid(row=1, column=0)
email_label = Label(text="Email/Username:")
email_label.grid(row=2, column=0)
password_label = Label(text="Password:")
password_label.grid(row=3, column=0)


website_input = Entry(width=21)
website_input.focus()
website_input.grid(row=1, column=1)
email_input = Entry(width=38)
email_input.insert(0, "shaqran124@gmail.com")
email_input.grid(row=2, column=1, columnspan=2)
password_input = Entry(width=21)
password_input.grid(row=3, column=1)


generate_password = Button(text="Generate Password", command=generated_password)
generate_password.grid(row=3, column=2)
add_button = Button(text="Add", width=36, command=save)  
add_button.grid(row=4, column=1, columnspan=2)
search_button = Button(text="Search", width=14, command=find_password)
search_button.grid(row=1, column=2)


window.mainloop()