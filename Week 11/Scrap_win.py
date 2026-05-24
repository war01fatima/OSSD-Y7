from Scrapper import get_car_data
from tkinter import ttk
import tkinter as tk
from PIL import Image, ImageTk


# ---------------- FUNCTION ----------------
import os

def display_data():
    car = dropdown.get().lower()

    try:
        base_path = os.path.dirname(__file__)
        img_path = os.path.join(base_path, "images", f"{car}.jpg")

        print(img_path)  # debug

        img = Image.open(img_path)
        img = img.resize((300, 180))

        photo = ImageTk.PhotoImage(img)
        image_label.config(image=photo)
        image_label.image = photo

    except Exception as e:
        print("Image error:", e)

    # -------- TABLE PART --------
    try:
        data = get_car_data(car)
        print(data)  # DEBUG (remove later if you want)
    except Exception as e:
        print("Scraper error:", e)
        return

    # clear table
    tree.delete(*tree.get_children())

    # insert data
    for item in data:
        name = item.get("name", "N/A")
        price = str(item.get("price", "N/A")).strip()

        tree.insert("", tk.END, values=(name, price))


# ---------------- GUI ----------------
root = tk.Tk()
root.title("Car Price Scraper PRO")
root.geometry("750x600")


# ---------------- DROPDOWN ----------------
cars = ['kia', 'honda', 'toyota', 'suzuki', 'hyundai']

dropdown = ttk.Combobox(root, values=cars, state="readonly", font=("Arial", 12))
dropdown.current(0)
dropdown.pack(pady=10)


# ---------------- BUTTON ----------------
tk.Button(root, text="Show Data", command=display_data, font=("Arial", 12)).pack(pady=5)


# ---------------- IMAGE ----------------
image_label = tk.Label(root)
image_label.pack(pady=10)


# ---------------- STYLE (FIX PRICE CUT ISSUE) ----------------
style = ttk.Style()
style.configure("Treeview", font=("Arial", 12), rowheight=30)
style.configure("Treeview.Heading", font=("Arial", 13, "bold"))


# ---------------- TABLE ----------------
tree = ttk.Treeview(root, columns=("Name", "Price"), show="headings")

tree.heading("Name", text="Car Name")
tree.heading("Price", text="Price")

tree.column("Name", width=350)
tree.column("Price", width=350, anchor="center")  # FIXED PRICE ISSUE

tree.pack(fill="both", expand=True, pady=10)


# ---------------- RUN ----------------
root.mainloop()



