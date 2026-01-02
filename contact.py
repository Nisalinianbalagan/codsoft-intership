import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

CONTACTS_FILE = "contacts.json"

def load_contacts():
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as file:
            return json.load(file)
    return {}

def save_contacts():
    with open(CONTACTS_FILE, "w") as file:
        json.dump(contacts, file, indent=4)

contacts = load_contacts()

root = tk.Tk()
root.title("Contact Book Manager")
root.configure(bg="#f4f6f9")
root.geometry("900x650")
root.resizable(False, False)

title_label = tk.Label(
    root,
    text="Contact Book Manager",
    font=("Segoe UI", 26, "bold"),
    bg="#2d3748",
    fg="#ffffff",
    pady=20
)
title_label.pack(fill="x")

input_frame = tk.Frame(root, bg="#f4f6f9", padx=30, pady=20)
input_frame.pack(fill="x")

labels = ["Name:", "Phone:", "Email:", "Address:"]
entries = []

for i, label_text in enumerate(labels):
    tk.Label(input_frame, text=label_text, font=("Segoe UI", 12, "bold"), bg="#f4f6f9", fg="#2d3748").grid(row=i, column=0, sticky="e", padx=(0,10), pady=8)
    entry = tk.Entry(input_frame, font=("Segoe UI", 12), width=40, relief="solid", bd=1, highlightthickness=1, highlightbackground="#cbd5e0")
    entry.grid(row=i, column=1, pady=8, padx=(0,20))
    entries.append(entry)

name_entry, phone_entry, email_entry, address_entry = entries

tk.Label(input_frame, text="Search:", font=("Segoe UI", 12, "bold"), bg="#f4f6f9", fg="#2d3748").grid(row=4, column=0, sticky="e", padx=(0,10), pady=12)
search_entry = tk.Entry(input_frame, font=("Segoe UI", 12), width=40, relief="solid", bd=1)
search_entry.grid(row=4, column=1, pady=12, padx=(0,20))

button_frame = tk.Frame(root, bg="#f4f6f9")
button_frame.pack(pady=15)

def add_contact():
    name = name_entry.get().strip()
    if not name:
        messagebox.showwarning("Input Error", "Name is required!")
        return
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()
    address = address_entry.get().strip()
    
    contacts[name] = {"phone": phone, "email": email, "address": address}
    save_contacts()
    clear_entries()
    update_contact_list()
    messagebox.showinfo("Success", f"Contact '{name}' added successfully!")

def update_contact():
    name = name_entry.get().strip()
    if not name or name not in contacts:
        messagebox.showwarning("Error", "Select a valid contact to update!")
        return
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()
    address = address_entry.get().strip()
    
    contacts[name] = {"phone": phone, "email": email, "address": address}
    save_contacts()
    clear_entries()
    update_contact_list()
    messagebox.showinfo("Success", f"Contact '{name}' updated successfully!")

def delete_contact():
    name = name_entry.get().strip()
    if not name or name not in contacts:
        messagebox.showwarning("Error", "Enter a valid name to delete!")
        return
    if messagebox.askyesno("Confirm Delete", f"Delete contact '{name}'?"):
        del contacts[name]
        save_contacts()
        clear_entries()
        update_contact_list()
        messagebox.showinfo("Success", f"Contact '{name}' deleted.")

def clear_entries():
    for entry in entries:
        entry.delete(0, tk.END)
    search_entry.delete(0, tk.END)

def search_contacts():
    query = search_entry.get().lower()
    tree.delete(*tree.get_children())
    for name, info in sorted(contacts.items()):
        if query in name.lower() or query in info["phone"]:
            tree.insert("", "end", values=(name, info["phone"], info["email"], info["address"]))

def update_contact_list():
    search_contacts()

def select_contact(event):
    selected = tree.focus()
    if selected:
        values = tree.item(selected, "values")
        clear_entries()
        name_entry.insert(0, values[0])
        phone_entry.insert(0, values[1])
        email_entry.insert(0, values[2])
        address_entry.insert(0, values[3])

tk.Button(button_frame, text="Add Contact", font=("Segoe UI", 11, "bold"), bg="#3182ce", fg="white", width=14, relief="flat", command=add_contact).grid(row=0, column=0, padx=12)
tk.Button(button_frame, text="Update Contact", font=("Segoe UI", 11, "bold"), bg="#319f6e", fg="white", width=15, relief="flat", command=update_contact).grid(row=0, column=1, padx=12)
tk.Button(button_frame, text="Delete Contact", font=("Segoe UI", 11, "bold"), bg="#e74c3c", fg="white", width=15, relief="flat", command=delete_contact).grid(row=0, column=2, padx=12)
tk.Button(button_frame, text="Clear Fields", font=("Segoe UI", 11), bg="#95a5a6", fg="white", width=14, relief="flat", command=clear_entries).grid(row=0, column=3, padx=12)
tk.Button(button_frame, text="Search", font=("Segoe UI", 11, "bold"), bg="#2d3748", fg="white", width=12, relief="flat", command=search_contacts).grid(row=0, column=4, padx=12)

list_frame = tk.Frame(root, bg="#f4f6f9")
list_frame.pack(fill="both", expand=True, padx=40, pady=20)

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", background="white", fieldbackground="white", font=("Segoe UI", 10))
style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"), background="#e2e8f0", foreground="#2d3748")
style.map("Treeview", background=[("selected", "#3182ce")])

columns = ("Name", "Phone", "Email", "Address")
tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=15)
tree.heading("Name", text="Name")
tree.heading("Phone", text="Phone Number")
tree.heading("Email", text="Email")
tree.heading("Address", text="Address")

tree.column("Name", width=180, anchor="w")
tree.column("Phone", width=160, anchor="center")
tree.column("Email", width=240, anchor="w")
tree.column("Address", width=300, anchor="w")

tree.pack(side="left", fill="both", expand=True)

scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")

tree.bind("<<TreeviewSelect>>", select_contact)

update_contact_list()

footer = tk.Label(root, text="Professional Contact Management • Secure & Reliable", font=("Segoe UI", 10), bg="#2d3748", fg="#cbd5e0", pady=12)
footer.pack(side="bottom", fill="x")

root.mainloop()