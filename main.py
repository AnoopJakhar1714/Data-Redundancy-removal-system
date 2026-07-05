import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from duplicate_detector import find_duplicates
from file_manager import delete_file
from database import create_database, save_scan, get_history
from report import export_report
import os
import subprocess


# -------------------- Browse Folder --------------------

def browse_folder():

    folder = filedialog.askdirectory()

    if folder:
        folder_path.set(folder)


# -------------------- Scan Files --------------------

def scan_files():

    tree.delete(*tree.get_children())

    folder = folder_path.get()

    if folder == "":
        messagebox.showwarning(
            "Warning",
            "Please select a folder."
        )
        return

    status.config(text="Scanning files...")

    progress["value"] = 20
    root.update_idletasks()

    duplicates = find_duplicates(folder)

    total_files = 0

    for root_dir, dirs, files in os.walk(folder):
        total_files += len(files)

    duplicate_count = len(duplicates)

    duplicate_size = 0

    for file in duplicates:

        try:
            duplicate_size += os.path.getsize(file)

        except:
            pass

    duplicate_size = round(
        duplicate_size / (1024 * 1024),
        2
    )

    total_files_label.config(
        text=str(total_files)
    )

    duplicate_label.config(
        text=str(duplicate_count)
    )

    space_label.config(
        text=str(duplicate_size) + " MB"
    )

    save_scan(folder, duplicate_count)

    progress["value"] = 100

    root.update_idletasks()

    if duplicate_count == 0:

        status.config(
            text="No Duplicate Files Found"
        )

        root.after(
            1000,
            lambda: progress.config(value=0)
        )

        return

    for file in duplicates:

        filename = os.path.basename(file)

        try:
            size = round(
                os.path.getsize(file) / 1024,
                2
            )

        except:
            size = 0

        tree.insert(
            "",
            "end",
            values=(
                filename,
                str(size) + " KB",
                file
            )
        )

    status.config(
        text=f"{duplicate_count} Duplicate Files Found"
    )

    root.after(
        1000,
        lambda: progress.config(value=0)
    )


# -------------------- Delete --------------------

def delete_selected():

    selected = tree.selection()

    if not selected:

        messagebox.showwarning(
            "Warning",
            "Select a file first."
        )

        return

    file_path = tree.item(
        selected[0]
    )["values"][2]

    if messagebox.askyesno(
        "Delete",
        "Delete selected file?"
    ):

        if delete_file(file_path):

            tree.delete(selected[0])

            messagebox.showinfo(
                "Success",
                "File Deleted Successfully."
            )

            status.config(
                text="File Deleted"
            )

        else:

            messagebox.showerror(
                "Error",
                "Unable to delete file."
            )


# -------------------- Open File Location --------------------

def open_location():

    selected = tree.selection()

    if not selected:

        messagebox.showwarning(
            "Warning",
            "Select a file first."
        )

        return

    file_path = tree.item(
        selected[0]
    )["values"][2]

    subprocess.run(
        ["explorer", "/select,", file_path]
    )


# -------------------- History --------------------

def show_history():

    history = tk.Toplevel(root)

    history.title("Scan History")

    history.geometry("800x400")

    history.configure(bg="#1E1E2E")

    columns = (
        "ID",
        "Folder",
        "Duplicates",
        "Date"
    )

    table = ttk.Treeview(
        history,
        columns=columns,
        show="headings"
    )

    for col in columns:

        table.heading(col, text=col)

        table.column(col, width=180)

    table.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=15
    )

    for row in get_history():

        table.insert(
            "",
            "end",
            values=row
        )


# -------------------- About --------------------

def about():

    messagebox.showinfo(

        "About",

        "Data Redundancy Removal System\n\n"

        "Developer : Anoop Jakhar\n\n"

        "Technology:\n"

        "• Python\n"

        "• Tkinter\n"

        "• SQLite\n"

        "• SHA-256\n\n"

        "CodeAlpha Internship Project"

    )
# -------------------- Main Window --------------------

root = tk.Tk()

create_database()

root.title("Data Redundancy Removal System")
root.geometry("1300x780")
root.configure(bg="#1E1E2E")

# -------------------- Styles --------------------

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    background="#313244",
    foreground="white",
    fieldbackground="#313244",
    rowheight=30,
    font=("Segoe UI",10)
)

style.configure(
    "Treeview.Heading",
    background="#89B4FA",
    foreground="black",
    font=("Segoe UI",11,"bold")
)

style.map(
    "Treeview",
    background=[("selected","#89B4FA")],
    foreground=[("selected","black")]
)

# -------------------- Header --------------------

header = tk.Frame(
    root,
    bg="#11111B",
    height=70
)

header.pack(fill="x")

title = tk.Label(
    header,
    text="📁 DATA REDUNDANCY REMOVAL SYSTEM",
    font=("Segoe UI",22,"bold"),
    fg="white",
    bg="#11111B"
)

title.pack(side="left",padx=25,pady=15)

about_btn = tk.Button(
    header,
    text="About",
    command=about,
    bg="#A855F7",
    fg="white",
    font=("Segoe UI",10,"bold"),
    relief="flat",
    padx=15
)

about_btn.pack(
    side="right",
    padx=20,
    pady=15
)

# ---------------- Dashboard ----------------

dashboard = tk.Frame(
    root,
    bg="#1E1E2E"
)

dashboard.pack(
    fill="x",
    pady=15
)

# -------- Card 1 --------

card1 = tk.Frame(
    dashboard,
    bg="#313244",
    width=250,
    height=90
)

card1.pack(
    side="left",
    padx=15
)

card1.pack_propagate(False)

tk.Label(
    card1,
    text="Total Files",
    bg="#313244",
    fg="white",
    font=("Segoe UI",12)
).pack(pady=5)

total_files_label = tk.Label(
    card1,
    text="0",
    bg="#313244",
    fg="#89B4FA",
    font=("Segoe UI",22,"bold")
)

total_files_label.pack()

# -------- Card 2 --------

card2 = tk.Frame(
    dashboard,
    bg="#313244",
    width=250,
    height=90
)

card2.pack(
    side="left",
    padx=15
)

card2.pack_propagate(False)

tk.Label(
    card2,
    text="Duplicate Files",
    bg="#313244",
    fg="white",
    font=("Segoe UI",12)
).pack(pady=5)

duplicate_label = tk.Label(
    card2,
    text="0",
    bg="#313244",
    fg="#F38BA8",
    font=("Segoe UI",22,"bold")
)

duplicate_label.pack()

# -------- Card 3 --------

card3 = tk.Frame(
    dashboard,
    bg="#313244",
    width=250,
    height=90
)

card3.pack(
    side="left",
    padx=15
)

card3.pack_propagate(False)

tk.Label(
    card3,
    text="Space Saved",
    bg="#313244",
    fg="white",
    font=("Segoe UI",12)
).pack(pady=5)

space_label = tk.Label(
    card3,
    text="0 MB",
    bg="#313244",
    fg="#A6E3A1",
    font=("Segoe UI",22,"bold")
)

space_label.pack()   
# ---------------- Folder Section ----------------

folder_card = tk.Frame(
    root,
    bg="#313244",
    padx=20,
    pady=15
)

folder_card.pack(
    fill="x",
    padx=20,
    pady=10
)

tk.Label(
    folder_card,
    text="Select Folder",
    bg="#313244",
    fg="white",
    font=("Segoe UI",12,"bold")
).grid(row=0,column=0,padx=5)

folder_path = tk.StringVar()

entry = tk.Entry(
    folder_card,
    textvariable=folder_path,
    width=75,
    font=("Segoe UI",11),
    relief="flat"
)

entry.grid(
    row=0,
    column=1,
    padx=10
)

browse_btn = tk.Button(
    folder_card,
    text="📂 Browse",
    command=browse_folder,
    bg="#3B82F6",
    fg="white",
    font=("Segoe UI",10,"bold"),
    relief="flat",
    padx=15
)

browse_btn.grid(
    row=0,
    column=2,
    padx=10
)

# ---------------- Buttons ----------------

button_frame = tk.Frame(
    root,
    bg="#1E1E2E"
)

button_frame.pack(
    pady=15
)

scan_btn = tk.Button(
    button_frame,
    text="🔍 Scan",
    command=scan_files,
    bg="#22C55E",
    fg="white",
    font=("Segoe UI",11,"bold"),
    width=16,
    relief="flat",
    pady=8
)

scan_btn.grid(row=0,column=0,padx=8)

delete_btn = tk.Button(
    button_frame,
    text="🗑 Delete",
    command=delete_selected,
    bg="#EF4444",
    fg="white",
    font=("Segoe UI",11,"bold"),
    width=16,
    relief="flat",
    pady=8
)

delete_btn.grid(row=0,column=1,padx=8)

location_btn = tk.Button(
    button_frame,
    text="📍 Open Location",
    command=open_location,
    bg="#F59E0B",
    fg="white",
    font=("Segoe UI",11,"bold"),
    width=16,
    relief="flat",
    pady=8
)

location_btn.grid(row=0,column=2,padx=8)

history_btn = tk.Button(
    button_frame,
    text="📜 History",
    command=show_history,
    bg="#6366F1",
    fg="white",
    font=("Segoe UI",11,"bold"),
    width=16,
    relief="flat",
    pady=8
)

history_btn.grid(row=0,column=3,padx=8)

export_btn = tk.Button(
    button_frame,
    text="📤 Export CSV",
    command=lambda: export_report(tree),
    bg="#A855F7",
    fg="white",
    font=("Segoe UI",11,"bold"),
    width=16,
    relief="flat",
    pady=8
)

export_btn.grid(row=0,column=4,padx=8)

# ---------------- Progress ----------------

progress = ttk.Progressbar(
    root,
    orient="horizontal",
    mode="determinate",
    length=900
)

progress.pack(
    pady=10
)

# ---------------- Table Card ----------------

table_card = tk.Frame(
    root,
    bg="#313244"
)

table_card.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)

columns = (
    "File Name",
    "Size",
    "Location"
)

tree = ttk.Treeview(
    table_card,
    columns=columns,
    show="headings",
    height=18
)

for col in columns:

    tree.heading(col,text=col)

    tree.column(
        col,
        width=350
    )

scroll = ttk.Scrollbar(
    table_card,
    orient="vertical",
    command=tree.yview
)

tree.configure(
    yscrollcommand=scroll.set
)

scroll.pack(
    side="right",
    fill="y"
)

tree.pack(
    fill="both",
    expand=True
)
# -------------------- Status Bar --------------------

status = tk.Label(
    root,
    text="Ready",
    bg="#11111B",
    fg="white",
    font=("Segoe UI",10),
    anchor="w",
    padx=15,
    pady=8
)

status.pack(fill="x", side="bottom")


# -------------------- Footer --------------------

footer = tk.Label(
    root,
    text="© 2026 | Data Redundancy Removal System | CodeAlpha Internship Project",
    bg="#1E1E2E",
    fg="#AAAAAA",
    font=("Segoe UI",9)
)

footer.pack(side="bottom", pady=5)


# -------------------- Keyboard Shortcuts --------------------

root.bind("<F5>", lambda e: scan_files())

root.bind("<Delete>", lambda e: delete_selected())

root.bind("<Control-e>", lambda e: export_report(tree))

root.bind("<Control-h>", lambda e: show_history())

root.bind("<Control-o>", lambda e: open_location())


# -------------------- Window Icon (Optional) --------------------

try:
    root.iconbitmap("icon.ico")
except:
    pass


# -------------------- Window Center --------------------

root.update_idletasks()

width = root.winfo_width()
height = root.winfo_height()

x = (root.winfo_screenwidth() // 2) - (width // 2)
y = (root.winfo_screenheight() // 2) - (height // 2)

root.geometry(f"{width}x{height}+{x}+{y}")


# -------------------- Start --------------------

status.config(text="Application Ready")

root.mainloop()