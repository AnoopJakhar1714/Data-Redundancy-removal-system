import csv
from tkinter import filedialog, messagebox


def export_report(tree):

    file = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV File", "*.csv")],
        title="Save Report"
    )

    if not file:
        return

    with open(file, "w", newline="", encoding="utf-8") as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow([
            "File Name",
            "Size",
            "Location"
        ])

        for item in tree.get_children():
            writer.writerow(tree.item(item)["values"])

    messagebox.showinfo(
        "Success",
        "Report exported successfully!"
    )