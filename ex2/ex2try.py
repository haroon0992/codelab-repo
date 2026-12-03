#importing tkinter and other modules
import os
import random
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

#GLOBAL VARIABLES

jokelist = []      # every joke from randomJokes.txt, each one stored as setup, punchline
currentjoke = []   # the joke on the screen right now, setup, punchline

#FUNCTIONS

#def switch brings the chosen frame to front
def switch_to_frame(frame):
    frame.tkraise()

#def displaymenu shows the menu
def displaymenu():
    switch_to_frame(menuframe)

#def loadjokes reads randomJokes.txt and fills the list with jokes
def loadjokes():
    global jokelist
    jokelist = []                                          #startong with an empty list each time
    try:                                                   #try block so a missing file wont crash the app
        with open(os.path.join(folder, 'randomJokes.txt'), 'r', encoding='utf-8') as file: # uses open to r = read mode, utf-8 so the is way of storing text as bytes so every cahracter turned into numbers when saved to fike
            lines = file.readlines()                       #readlines puts every line of the file in a list
        for line in lines:                                 #going through each line one by one
            line = line.strip()                            #strip removes the hidden \n at the end of the line
            if line:                                       #skips empty lines
                parts = line.split('?', 1)                 #splits at the FIRST ? only, so we get (setup, punchline)
                setup = parts[0] + '?'                     #split removes the ?, so we add it back to the setup
                punchline = parts[1].strip()               #the punchline is everything after the'?""
                jokelist.append([setup, punchline])        #adds the pair to the list
    except FileNotFoundError:
        messagebox.showerror("Error", "randomJokes.txt not found. Put it in the same folder as this file.")
        root.destroy()                                     #closes the app because there are no jokes to tell

#def startjokes runs when the Alexa button is clicked, switches to joke frame and shows a joke
def startjokes():
    switch_to_frame(jokeframe)
    showjoke()

#def showjoke picks a random joke and shows only the setup
def showjoke():
    global currentjoke
    jokenum = random.randint(1, len(jokelist))   # random joke number, len counts how many jokes are in the list
    currentjoke = jokelist[jokenum - 1]       # -1 because python starts counting from 0

    joke_canvas.itemconfig(joke_text, text=currentjoke[0])          # [0] is the setup
    joke_canvas.itemconfig(punchline_text, text="")                 # clears the old punchline so it is hidden again
    joke_canvas.itemconfig(jokenum_text, text=f"Joke {jokenum} of {len(jokelist)}")

#def showpunchline shows the punchline below the setup
def showpunchline():
    joke_canvas.itemconfig(punchline_text, text=currentjoke[1])     #1 is the punchline

#main window
root = Tk()
root.title('alexa tell me a joke')
root.geometry('450x750')
root.resizable(False, False)

folder = os.path.dirname(os.path.abspath(__file__))

#2 frames
menuframe = Frame(root)
jokeframe = Frame(root)
for f in (menuframe, jokeframe):
    f.place(x=0, y=0, width=450, height=750)

#widgets for MENU FRAME
BG1image = ImageTk.PhotoImage(Image.open(os.path.join(folder, 'assets', 'bg1.png')).resize((450, 750)))

# Creating a Canvas for Page 1
menu_canvas = Canvas(menuframe, width=450, height=750, bd=0, highlightthickness=0)
menu_canvas.pack(fill="both", expand=True)
menu_canvas.create_image(0, 0, image=BG1image, anchor="nw")

# Draw text directly on the canvas
menu_canvas.create_text(225, 330, text="Joke Generator", font=('Arial', 26, 'bold'), fill='white')
menu_canvas.create_text(225, 370, text="Ask Alexa for a joke", font=('Arial', 12), fill='#a0b2c6')

#buttons
Button(menuframe, text="Alexa tell me a Joke", width=22, height=2, font=('Arial', 14, 'bold'),
       fg='white', bg='#27a9a5', activebackground='#27a9a5', activeforeground='white',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=startjokes).place(relx=0.5, rely=0.58, anchor=CENTER)
Button(menuframe, text="Quit", width=22, height=2, font=('Arial', 14, 'bold'),
       fg='white', bg='#e94b63', activebackground='#e94b63', activeforeground='white',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=lambda: root.destroy()).place(relx=0.5, rely=0.68, anchor=CENTER)

#WIDGETS JOKE FRAME
bg2_img = ImageTk.PhotoImage(Image.open(os.path.join(folder, 'assets', 'bg2.png')).resize((450, 750)))

# now creating a Canvas for Page 2
joke_canvas = Canvas(jokeframe, width=450, height=750, bd=0, highlightthickness=0)
joke_canvas.pack(fill="both", expand=True)
joke_canvas.create_image(0, 0, image=bg2_img, anchor="nw")

# Drawing the heading
joke_canvas.create_text(225, 80, text="Random Joke", font=('Arial', 22, 'bold'), fill='white')

# Draw the Joke Box background
joke_canvas.create_rectangle(25, 200, 425, 380, fill="#2E1E53", outline='')

# Text items for the setup, punchline and joke number (these get updated in showjoke / showpunchline)
joke_text = joke_canvas.create_text(225, 245, text="", font=('Arial', 14, 'bold'), fill='#f6f4ee', width=360, justify="center")
punchline_text = joke_canvas.create_text(225, 313, text="", font=('Arial', 14, 'bold'), fill='#f2b134', width=360, justify="center") # gold, sits below the setup
jokenum_text = joke_canvas.create_text(225, 362, text="", font=('Arial', 10, 'bold'), fill='#a0b2c6')

# Buttons for JOKE FRAME
Button(jokeframe, text="Show Punchline", width=22, height=2, font=('Arial', 14, 'bold'),
       fg='white', bg='#27a9a5', activebackground='#27a9a5', activeforeground='white',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=showpunchline).place(relx=0.5, rely=0.65, anchor=CENTER)
Button(jokeframe, text="Next Joke", width=22, height=2, font=('Arial', 14, 'bold'),
       fg='black', bg='#f2b134', activebackground='#f2b134', activeforeground='black',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=showjoke).place(relx=0.5, rely=0.75, anchor=CENTER)
Button(jokeframe, text="Quit", width=22, height=2, font=('Arial', 14, 'bold'),
       fg='white', bg='#e94b63', activebackground='#e94b63', activeforeground='white',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=lambda: root.destroy()).place(relx=0.5, rely=0.85, anchor=CENTER)

loadjokes()
displaymenu()
root.mainloop()