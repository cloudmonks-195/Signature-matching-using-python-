import tkinter as tk
from tkinter import Canvas, Button, filedialog, messagebox, Label, Frame
from PIL import Image, ImageDraw
import os
import cv2
from signature import match

# Threshold for matching
THRESHOLD = 85

def browsefunc(ent):
    filename = filedialog.askopenfilename(filetypes=[("image", ".jpeg"), ("image", ".png"), ("image", ".jpg")])
    ent.delete(0, tk.END)
    ent.insert(tk.END, filename)

class SignaturePad:
    def __init__(self, root, save_path, entry):
        self.root = root
        self.save_path = save_path
        self.entry = entry
        self.root.title("Draw Your Signature")
        self.canvas = Canvas(root, bg='white', width=400, height=200, relief='ridge', borderwidth=2)
        self.canvas.pack(pady=10)
        self.button = Button(root, text='Save Signature', font=("Arial", 12, "bold"), bg='#4CAF50', fg='white', command=self.save)
        self.button.pack(pady=5)
        self.image = Image.new('RGB', (400, 200), 'white')
        self.draw = ImageDraw.Draw(self.image)
        self.canvas.bind('<B1-Motion>', self.paint)

    def paint(self, event):
        x1, y1 = event.x - 2, event.y - 2
        x2, y2 = event.x + 2, event.y + 2
        self.canvas.create_oval(x1, y1, x2, y2, fill='black', width=5)
        self.draw.line([x1, y1, x2, y2], fill='black', width=5)

    def save(self):
        self.image.save(self.save_path)
        self.entry.delete(0, tk.END)
        self.entry.insert(tk.END, self.save_path)
        self.root.destroy()

def captureSignature(sign, entry):
    save_path = f'./temp/test_img{sign}.png'
    if not os.path.isdir('temp'):
        os.mkdir('temp')
    root = tk.Toplevel()
    SignaturePad(root, save_path, entry)
    root.mainloop()
    return save_path

def checkSimilarity(path1, path2):
    if not os.path.exists(path1) or not os.path.exists(path2):
        messagebox.showerror("Error", "One or both signature files are missing.")
        return
    
    result = match(path1, path2)
    if result >= 80:
        messagebox.showinfo("Success", f"Signatures match ({result}% similarity)")
    else:
        messagebox.showerror("Failure", f"Signatures do NOT match ({result}% similarity)")

# Tkinter UI root
root = tk.Tk()
root.title("Signature Matching System")
root.geometry("500x400")
root.configure(bg='#f0f0f0')

frame = Frame(root, bg='#ffffff', relief='ridge', borderwidth=2, padx=10, pady=10)
frame.pack(pady=20)

Label(frame, text="Signature 1", font=("Arial", 12, "bold"), bg='#ffffff').pack()
img1_entry = tk.Entry(frame, font=("Arial", 10))
img1_entry.pack(pady=5)
Button(frame, text="Capture", font=("Arial", 10, "bold"), bg='#008CBA', fg='white', command=lambda: captureSignature(1, img1_entry)).pack(pady=2)
Button(frame, text="Browse", font=("Arial", 10, "bold"), bg='#555555', fg='white', command=lambda: browsefunc(img1_entry)).pack(pady=2)

Label(frame, text="Signature 2", font=("Arial", 12, "bold"), bg='#ffffff').pack()
img2_entry = tk.Entry(frame, font=("Arial", 10))
img2_entry.pack(pady=5)
Button(frame, text="Capture", font=("Arial", 10, "bold"), bg='#008CBA', fg='white', command=lambda: captureSignature(2, img2_entry)).pack(pady=2)
Button(frame, text="Browse", font=("Arial", 10, "bold"), bg='#555555', fg='white', command=lambda: browsefunc(img2_entry)).pack(pady=2)

Button(root, text="Compare Signatures", font=("Arial", 12, "bold"), bg='#4CAF50', fg='white', command=lambda: checkSimilarity(img1_entry.get(), img2_entry.get())).pack(pady=10)

root.mainloop()