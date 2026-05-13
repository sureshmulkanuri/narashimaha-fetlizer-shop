import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

# =========================
# DATABASE SETUP
# =========================
conn = sqlite3.connect('fertilizer_shop.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price REAL,
    stock INTEGER,
    gst REAL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT,
    quantity INTEGER,
    total REAL,
    date TEXT
)
''')

conn.commit()

# =========================
# MAIN WINDOW
# =========================
root = tk.Tk()
root.title("Fertilizer Shop Billing Software")
root.geometry("1000x650")
root.configure(bg="#f2f2f2")

# =========================
# TITLE
# =========================
header = tk.Label(
    root,
    text="FERTILIZER SHOP BILLING SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#2e8b57",
    fg="white",
    pady=10
)
header.pack(fill="x")

# =========================
# PRODUCT ENTRY FRAME
# =========================
frame = tk.Frame(root, bg="white", padx=15, pady=15)
frame.pack(pady=15, padx=15, fill="x")

# Product Name
name_label = tk.Label(frame, text="Product Name", bg="white", font=("Arial", 11))
name_label.grid(row=0, column=0, padx=10, pady=5)
name_entry = tk.Entry(frame, width=25)
name_entry.grid(row=0, column=1, padx=10)

# Price
price_label = tk.Label(frame, text="Price", bg="white", font=("Arial", 11))
price_label.grid(row=0, column=2, padx=10)
price_entry = tk.Entry(frame, width=15)
price_entry.grid(row=0, column=3)

# Stock
stock_label = tk.Label(frame, text="Stock", bg="white", font=("Arial", 11))
stock_label.grid(row=0, column=4, padx=10)
stock_entry = tk.Entry(frame, width=15)
stock_entry.grid(row=0, column=5)

# GST
gst_label = tk.Label(frame, text="GST %", bg="white", font=("Arial", 11))
gst_label.grid(row=0, column=6, padx=10)
gst_entry = tk.Entry(frame, width=10)
gst_entry.grid(row=0, column=7)

# =========================
# FUNCTIONS
# =========================
def add_product():
    try:
        name = name_entry.get()
        price = price_entry.get()
        stock = stock_entry.get()
        gst = gst_entry.get()

        if name == "" or price == "" or stock == "" or gst == "":
            messagebox.showerror("Error", "Please fill all fields")
            return

        price = float(price)
        stock = int(stock)
        gst = float(gst)

    except ValueError:
        messagebox.showerror("Input Error", "Price, Stock and GST must be numeric values")
        return

    cursor.execute(l fields")
            return

        price = float(price)
        stock = int(stock)
        gst = float(gst)

    except ValueError:
        messagebox.showerror("Input Error", "Price, Stock and GST must be numeric values")
        return

    cursor.execute(
        "INSERT INTO products (name, price, stock, gst) VALUES (?, ?, ?, ?)",
        (name, float(price), int(stock), float(gst))
    )
    conn.commit()

    messagebox.showinfo("Success", "Product Added Successfully")
    clear_fields()
    load_products()


def clear_fields():
    name_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    stock_entry.delete(0, tk.END)
    gst_entry.delete(0, tk.END)


def load_products():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM proditem = tree.item(selected[0])etchall()

    for row in rows:
        tree.insert("", tk.END, values=row)


def delete_product():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select a product")
        return

    
    product_id = item['values'][0]

    cursor.execute("DELETE FROM products WHERE id=?", (product_id,))
    conn.commit()

    messagebox.showinfo("Deleted", "Product Deleted")
    load_products()


def generate_bill():
    selected = tree.selection()
item = tree.item(selected[0])    messagebox.showwarning("Warning", "Select a product")
        return

    quantity = quantity_entry.get()

    if quantity == "":
        messagebox.shtry:
        quantity = int(quantity)
    except ValueError:
        messagebox.showerror("Input Error", "Quantity must be a number")
        returnquantity")
        return

    item = tree.item(selected)
  
    product_id = values[0]
    product_name = values[1]
    price = values[2]
    stock = values[3]
    gst = values[4]

    quantity = int(quantity)

    if quantity > stock:
       tock Error", "Not enough stock")
        return

    subtotal = price * quantity
    gst_amount = subtotal * (gst / 100)
    total = subtotal + gst_amount

    # Update stock
    new_stock = stock - quantity
    cursor.execute(
        "UPDATE products SET stock=? WHERE id=?",
        (new_stock, product_id)
    )

    # Save sale
    cursor.execute(
        "INSERT INTO sales (product_name, quantity, total, date) VALUES (?, ?, ?, ?)",
        (product_name, quantity, total, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )

    conn.commit()

    # Bill popup
    bill_window = tk.Toplevel(root)
    bill_window.title("Invoice")
    bill_window.geometry("400x400")

    bill_text = f'''
    ============================
          FERTILIZER SHOP
    ============================

    Product : {product_name}
    Quantity: {quantity}
    Price   : ₹{price}

    Subtotal: ₹{subtotal:.2f}
    GST     : ₹{gst_amount:.2f}

    ----------------------------
    TOTAL   : ₹{total:.2f}
    ----------------------------

    Thank You Visit Again!
    '''

    tk.Label(
        bill_window,
        text=bill_text,
        justify="left",
        font=("Courier", 12)
    ).pack(pady=20)

    load_products()

# =========================
# BUTTONS
# =========================
button_frame = tk.Frame(root, bg="#f2f2f2")
button_frame.pack(pady=10)

add_btn = tk.Button(
    button_frame,
    text="Add Product",
    command=add_product,
    bg="#2e8b57",
    fg="white",
    width=15,
    font=("Arial", 11, "bold")
)
add_btn.grid(row=0, column=0, padx=10)

remove_btn = tk.Button(
    button_frame,
    text="Delete Product",
    command=delete_product,
    bg="#b22222",
    fg="white",
    width=15,
    font=("Arial", 11, "bold")
)
remove_btn.grid(row=0, column=1, padx=10)

# =========================
# PRODUCT TABLE
# =========================
table_frame = tk.Frame(root)
table_frame.pack(fill="both", expand=True, padx=20, pady=10)

columns = ("ID", "Name", "Price", "Stock", "GST")


tree = ttk.Treeview(table_frame, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150)


tree.pack(fill="both", expand=True)

# =========================
# BILLING SECTION
# =========================
bill_frame = tk.Frame(root, bg="white", pady=10)
bill_frame.pack(fill="x", padx=20, pady=10)

quantity_label = tk.Label(bill_frame, text="Quantity", bg="white", font=("Arial", 11))
quantity_label.grid(row=0, column=0, padx=10)

quantity_entry = tk.Entry(bill_frame, width=15)
quantity_entry.grid(row=0, column=1)

bill_btn = tk.Button(
    bill_frame,
    text="Generate Bill",
    command=generate_bill,
    bg="#1e90ff",
    fg="white",
    width=20,
    font=("Arial", 11, "bold")
)

bill_btn.grid(row=0, column=2, padx=20)

# =========================
# LOAD DATA
# =========================
load_products()

# =========================
# START APP
# =========================
root.mainloop()
