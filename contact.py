import tkinter as tk
from tkinter import messagebox

contacts = []


def add_contact():
    name = name_var.get().strip()
    phone = phone_var.get().strip()
    email = email_var.get().strip()
    address = address_var.get().strip()

    if not name or not phone:
        messagebox.showwarning("Input Error", "Name and phone are required.")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }
    contacts.append(contact)
    refresh_listbox()
    clear_fields()
    messagebox.showinfo("Success", "Contact added successfully.")


def refresh_listbox(filtered=None):
    """Refresh listbox with all contacts or a filtered list."""
    contact_list.delete(0, tk.END)
    data = filtered if filtered is not None else contacts
    for c in data:
        contact_list.insert(tk.END, f"{c['name']} | {c['phone']}")


def on_select(event):
    if not contact_list.curselection():
        return
    index = contact_list.curselection()[0]
    contact = current_view[index]
    name_var.set(contact["name"])
    phone_var.set(contact["phone"])
    email_var.set(contact["email"])
    address_var.set(contact["address"])


def update_contact():
    if not contact_list.curselection():
        messagebox.showwarning("Select", "Select a contact to update.")
        return
    index = contact_list.curselection()[0]
    contact = current_view[index]

    contact["name"] = name_var.get().strip()
    contact["phone"] = phone_var.get().strip()
    contact["email"] = email_var.get().strip()
    contact["address"] = address_var.get().strip()

    refresh_listbox()
    messagebox.showinfo("Success", "Contact updated successfully.")


def delete_contact():
    if not contact_list.curselection():
        messagebox.showwarning("Select", "Select a contact to delete.")
        return
    index = contact_list.curselection()[0]
    contact = current_view[index]
    contacts.remove(contact)
    refresh_listbox()
    clear_fields()
    messagebox.showinfo("Deleted", "Contact deleted successfully.")


def clear_fields():
    name_var.set("")
    phone_var.set("")
    email_var.set("")
    address_var.set("")


def search_contacts():
    term = search_var.get().strip().lower()
    if not term:
        # show all if search box empty
        refresh_listbox()
        update_current_view(contacts)
        return

    filtered = [
        c for c in contacts
        if term in c["name"].lower() or term in c["phone"]
    ]
    update_current_view(filtered)
    refresh_listbox(filtered)
    if not filtered:
        messagebox.showinfo("Search", "No matching contacts found.")


def update_current_view(data):
    global current_view
    current_view = data


# ---------- GUI SETUP ----------
root = tk.Tk()
root.title("Contact Management System")

# Variables
name_var = tk.StringVar()
phone_var = tk.StringVar()
email_var = tk.StringVar()
address_var = tk.StringVar()
search_var = tk.StringVar()
current_view = contacts  # list currently shown in listbox

# Left frame for form
form_frame = tk.Frame(root, padx=10, pady=10)
form_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

tk.Label(form_frame, text="Name").grid(row=0, column=0, sticky="w")
tk.Entry(form_frame, textvariable=name_var, width=30).grid(row=0, column=1)

tk.Label(form_frame, text="Phone").grid(row=1, column=0, sticky="w")
tk.Entry(form_frame, textvariable=phone_var, width=30).grid(row=1, column=1)

tk.Label(form_frame, text="Email").grid(row=2, column=0, sticky="w")
tk.Entry(form_frame, textvariable=email_var, width=30).grid(row=2, column=1)

tk.Label(form_frame, text="Address").grid(row=3, column=0, sticky="w")
tk.Entry(form_frame, textvariable=address_var, width=30).grid(row=3, column=1)

tk.Button(form_frame, text="Add", width=10, command=add_contact).grid(row=4, column=0, pady=5)
tk.Button(form_frame, text="Update", width=10, command=update_contact).grid(row=4, column=1, pady=5, sticky="w")
tk.Button(form_frame, text="Delete", width=10, command=delete_contact).grid(row=5, column=0, pady=5)
tk.Button(form_frame, text="Clear", width=10, command=clear_fields).grid(row=5, column=1, pady=5, sticky="w")

# Right frame for listbox + search
list_frame = tk.Frame(root, padx=10, pady=10)
list_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

tk.Label(list_frame, text="Search (name or phone)").pack(anchor="w")
search_entry = tk.Entry(list_frame, textvariable=search_var)
search_entry.pack(fill=tk.X)
tk.Button(list_frame, text="Search", command=search_contacts).pack(pady=5, anchor="w")

tk.Label(list_frame, text="Contacts").pack(anchor="w")

contact_list = tk.Listbox(list_frame, width=40, height=15)
contact_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL, command=contact_list.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
contact_list.config(yscrollcommand=scrollbar.set)

contact_list.bind("<<ListboxSelect>>", on_select)

refresh_listbox()
root.mainloop()
