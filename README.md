# 📌 Password Manager — Python (Tkinter)

A simple, efficient, and user-friendly **Password Manager** built with **Python, Tkinter, and JSON-based storage**.
The app allows users to:

- ✔ Generate strong random passwords
- ✔ Save website login details
- ✔ Search saved credentials
- ✔ Automatically copy passwords to clipboard
- ✔ Store everything safely inside a local password.json

## 🖼 Features

### 1. Password Generator

Generates complex passwords containing:

- Uppercase & lowercase letters
- Numbers
- Symbols
- Each generated password is automatically:
- Inserted into the input field
- Copied to clipboard (via pyperclip)

### 2. Save Credentials

Stores:

- Website
- Email/Username
- Password

Storage is handled in a local JSON file:

**password.json**

Automatic behavior:

- Creates password.json if missing
- Merges new entries without deleting previous data
- Asks for confirmation before saving

### 3. Search Stored Passwords

Using the Search button, you can instantly retrieve saved credentials:

- Displays email & password in a popup window
- Shows an error if the website doesn’t exist in the file
- Handles missing JSON file safely

### 4. Clean Tkinter UI

- Simple and modern layout
- Auto-focus on "Website" field
- Logo support (logo.png)
- Button layout optimized for smooth workflow

## 🛠 Technologies Used

| Component |	Technology |
| :-------- | ---------: |
| GUI | Tkinter |
| Data Storage | JSON |
| Clipboard	| pyperclip |
| Random Passwords | random module |

## 📁 Project Structure
```bash
📦 Password Manager
 ┣ 📜 main.py
 ┣ 🖼 logo.png
 ┣ 📄 password.json   # Auto-created after first save
 ┗ 📜 README.md
```

## 🚀 Getting Started
1. Install required libraries
```bash
pip install pyperclip
```
2. Run the program
```bash
python main.py
```

## 📌 How It Works
### 🔸 Generating Passwords

Click Generate Password
- → A strong password is created
- → It is copied to clipboard automatically

### 🔸 Saving Data

Click Add
- → Confirms details
- → Saves data to password.json

### 🔸 Searching Data

Click Search
- → Displays the stored email/password for that website

## 🧠 Code Highlights
- ✔ Exception handling for missing files
- ✔ User-friendly message prompts
- ✔ Clean JSON updating logic
- ✔ Randomized secure password generator
