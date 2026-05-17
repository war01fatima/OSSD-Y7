import tkinter as tk
from tkinter import messagebox

def read_file():
    try:
        with open("users.txt", "r") as file:
            return file.readlines()
    except:
        return []

def write_file(fname, lname, password):
    username = fname.lower() + lname.lower()

    with open("users.txt", "a") as file:
        file.write(fname + "," + lname + "," + username + "," + password + "\n")

def login():
    username = entry_user.get().strip()
    password = entry_pass.get().strip()

    users = read_file()
    if not users:
        root.bell()
        messagebox.showerror("Error", "No account found. Please Sign Up first.")
        return

    for user in users:
        parts = user.strip().split(",")

        if len(parts) != 4:
            continue
        f, l, u, p = parts

        if u == username and p == password:
            root.bell()
            messagebox.showinfo("Success", "Login Successful")

            login_frame.pack_forget()
            home_label.config(text="Welcome " + f + " " + l)
            home_frame.pack()
            return

    root.bell()
    messagebox.showerror("Error", "Invalid Username or Password")

def signup():
    fname = entry_fname.get().strip()
    lname = entry_lname.get().strip()
    password = entry_spass.get().strip()

    if fname == "" or lname == "" or password == "":
        root.bell()
        messagebox.showerror("Error", "All fields required")
        return

    write_file(fname, lname, password)

    root.bell()
    messagebox.showinfo("Success", "Account Created")

    signup_frame.pack_forget()
    login_frame.pack()

def show_signup():
    login_frame.pack_forget()
    signup_frame.pack()

def show_login():
    signup_frame.pack_forget()
    login_frame.pack()

def show_home():
    login_frame.pack_forget()
    home_frame.pack()
    
# Main Window 

root = tk.Tk()
root.title("Login System")
root.geometry("450x350")

#For Login Frame 

login_frame = tk.Frame(root)

tk.Label(login_frame, text="Username").grid(row=0, column=0, padx=10, pady=5)
entry_user = tk.Entry(login_frame)
entry_user.grid(row=0, column=1)

tk.Label(login_frame, text="Password").grid(row=1, column=0, padx=10, pady=5)
entry_pass = tk.Entry(login_frame, show="*")
entry_pass.grid(row=1, column=1)

tk.Button(login_frame, text="Login", command=login).grid(row=2, column=0, pady=10)
tk.Button(login_frame, text="Go Signup", command=show_signup).grid(row=2, column=1)

login_frame.pack()

#SignUp Frame --------

signup_frame = tk.Frame(root)

tk.Label(signup_frame, text="First Name").grid(row=0, column=0, padx=10, pady=5)
entry_fname = tk.Entry(signup_frame)
entry_fname.grid(row=0, column=1)

tk.Label(signup_frame, text="Last Name").grid(row=1, column=0, padx=10, pady=5)
entry_lname = tk.Entry(signup_frame)
entry_lname.grid(row=1, column=1)

tk.Label(signup_frame, text="Password").grid(row=2, column=0, padx=10, pady=5)
entry_spass = tk.Entry(signup_frame, show="*")
entry_spass.grid(row=2, column=1)

tk.Button(signup_frame, text="Create Account", command=signup).grid(row=3, column=0, pady=10)
tk.Button(signup_frame, text="Back", command=show_login).grid(row=3, column=1)

# Home Frame -------------

home_frame = tk.Frame(root)

home_label = tk.Label(home_frame, text="Welcome", font=("Arial", 14))
home_label.pack(pady=40)

tk.Button(home_frame, text="Logout", command=lambda: (home_frame.pack_forget(), login_frame.pack())).pack()

# Footer Lable ------------

tk.Label(root, text="Login System with Validation").pack(side="bottom", pady=5)

root.mainloop()