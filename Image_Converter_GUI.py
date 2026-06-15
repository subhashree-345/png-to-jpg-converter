import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image

# Create main window
root = tk.Tk()
root.title("PNG to JPG Converter")
root.geometry("400x300")
root.resizable(False, False)

# Variable to store image
im1 = None

# Title Label
title_label = tk.Label(
    root,
    text="Image Converter",
    font=("Helvetica", 20, "bold")
)
title_label.pack(pady=20)

# Function to select PNG file
def get_png():
    global im1

    file_path = filedialog.askopenfilename(
        title="Select PNG File",
        filetypes=[("PNG Files", "*.png")]
    )

    if file_path:
        try:
            im1 = Image.open(file_path)
            messagebox.showinfo(
                "Success",
                "PNG file selected successfully!"
            )
        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Could not open image.\n{e}"
            )

# Function to convert PNG to JPG
def convert():
    global im1

    if im1 is None:
        messagebox.showwarning(
            "Warning",
            "Please select a PNG file first."
        )
        return

    export_file_path = filedialog.asksaveasfilename(
        defaultextension=".jpg",
        filetypes=[("JPEG Files", "*.jpg")]
    )

    if export_file_path:
        try:
            # Convert PNG to RGB to avoid RGBA issues
            rgb_image = im1.convert("RGB")

            rgb_image.save(export_file_path)

            messagebox.showinfo(
                "Success",
                "Image converted successfully!"
            )

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Conversion failed.\n{e}"
            )

# Select PNG Button
select_button = tk.Button(
    root,
    text="Select PNG File",
    command=get_png,
    bg="royalblue",
    fg="white",
    font=("Helvetica", 12, "bold"),
    width=20
)
select_button.pack(pady=10)

# Convert Button
convert_button = tk.Button(
    root,
    text="Convert PNG to JPG",
    command=convert,
    bg="green",
    fg="white",
    font=("Helvetica", 12, "bold"),
    width=20
)
convert_button.pack(pady=10)

# Exit Button
exit_button = tk.Button(
    root,
    text="Exit",
    command=root.destroy,
    bg="red",
    fg="white",
    font=("Helvetica", 12, "bold"),
    width=20
)
exit_button.pack(pady=10)

# Run Application
root.mainloop()

# pip install pillow -- is required