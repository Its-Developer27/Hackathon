from customtkinter import *
from tk_animations import TkAnimations

animations = TkAnimations()
app = CTk()
app.configure(fg_colour='#F5F7FA')
app.geometry("1000x600")


full_text = "BASIC LOGIN"
login_label = CTkLabel(app, text="", font=("Arial", 32, "bold"), text_color="#F472B6")
login_label.place(relx='0.37', rely='0.2')
def animate_text(index=0):
    if index <= len(full_text):
        login_label.configure(text=full_text[:index])
        app.after(500, animate_text, index + 1)  # adjust speed (150 ms per char)

animate_text() 


user_name_text = CTkEntry(master=app,placeholder_text='User Name',fg_color='#FFF5F7',text_color='#374151')
user_name_text.place(relx='0.4',rely='0.3')

state_text = CTkEntry(master=app,placeholder_text='State',fg_color='#FFF5F7',text_color='#374151')
state_text.place(relx='0.4',rely='0.4')


gender_box = CTkComboBox(master=app,values=['Male','Female','Others'])
gender_box.place(relx='0.4',rely='0.5')


btn = CTkButton(master=app,text='Submit!',fg_color='#FDA4AF',text_color='#374151',hover_color='#C4B5FD')
btn.place(relx='0.4',rely='0.7')


animations.animate_fade_in(app, duration=600)

app.mainloop()