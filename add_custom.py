from customtkinter import *
import tkinter as tk

app = CTk()
app.geometry("1000x600")
app.title("Pastel Login")

# Create canvas for gradient
canvas = tk.Canvas(app, width=1000, height=600, highlightthickness=0, bd=0)
canvas.pack(fill="both", expand=True)

def draw_gradient(canvas, color1, color2):
    steps = 300
    for i in range(steps):
        r1, g1, b1 = app.winfo_rgb(color1)
        r2, g2, b2 = app.winfo_rgb(color2)

        r = int(r1 + (r2 - r1) * (i / steps)) // 256
        g = int(g1 + (g2 - g1) * (i / steps)) // 256
        b = int(b1 + (b2 - b1) * (i / steps)) // 256

        color = f"#{r:02x}{g:02x}{b:02x}"
        y1 = int((600 / steps) * i)
        y2 = int((600 / steps) * (i + 1))
        canvas.create_rectangle(0, y1, 1000, y2, outline="", fill=color)

# Pastel gradient (peach → lavender)
draw_gradient(canvas, "#FDE2E4", "#E0BBE4")

# Add heading text directly to canvas
full_text = "BASIC LOGIN"
text_id = canvas.create_text(500, 100, text="", font=("Arial", 40, "bold"), 
                             fill="#6B21A8")

def animate_text(index=0):
    if index <= len(full_text):
        canvas.itemconfig(text_id, text=full_text[:index])
        app.after(200, animate_text, index + 1)

animate_text()

# Place CTk widgets ABOVE canvas using place()
user_name_text = CTkEntry(master=app, placeholder_text='User Name', 
                          fg_color='#FFF5F7', text_color='#374151')
user_name_text.place(relx=0.4, rely=0.3)

state_text = CTkEntry(master=app, placeholder_text='State', 
                      fg_color='#FFF5F7', text_color='#374151')
state_text.place(relx=0.4, rely=0.4)

gender_box = CTkComboBox(master=app, values=['Male', 'Female', 'Others'])
gender_box.place(relx=0.4, rely=0.5)

btn = CTkButton(master=app, text='Submit!', fg_color='#F9A8D4', 
                text_color='black', hover_color='#C084FC')
btn.place(relx=0.4, rely=0.65)

app.mainloop()