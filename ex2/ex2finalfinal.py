#importing tkinter and other modules
import os
import random
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

#GLOBAL VARIABLES 

jokelist = []
currentjoke = ""

#FUNCTIONS

#def switch brings the chosen frame to front
def switch_to_frame(frame):
    frame.tkraise()

#def displaymenu shows the menu
def displaymenu():
    switch_to_frame(menuframe)

#def startjokes it loads the jokes and switches to joke frame and shows a random joke
def startjokes():
    loadjokes()
    switch_to_frame(jokeframe)
    showjoke()

#def loadjokes fills the list with jokes
def loadjokes():
    global jokelist
    jokelist = [
        "Why did the chicken cross the road? To get to the other side.",
        "What happens if you boil a clown? You get a laughing stock.",
        "Why did the car get a flat tire? Because there was a fork in the road!",
        "How did the hipster burn his mouth? He ate his pizza before it was cool.",
        "What did the janitor say when he jumped out of the closet? SUPPLIES!!!!",
        "Have you heard about the band 1023MB? They haven't got a gig yet...",
        "Why does the golfer wear two pants? He's afraid he might get a Hole-in-one.",
        "Why should you wear glasses to maths class? It helps with division.",
        "Why does it take pirates so long to learn the alphabet? They could spend years at C.",
        "Why did the woman go on the date with the mushroom? He was a fun-ghi.",
        "Why do bananas never get lonely? They hang out in bunches.",
        "What did the buffalo say when his kid went to college? Bison.",
        "Why shouldn't you tell secrets in a cornfield? Too many ears.",
        "Why did the can crusher quit his job? It was soda pressing.",
        "Why did the birthday boy wrap himself in paper? He wanted to live in the present.",
        "What does a house wear? A dress.",
        "Why couldn't the toilet paper cross the road? It got stuck in a crack.",
        "Why didn't the bike want to go anywhere? It was two-tired!",
        "Why are chemists great at solving problems? They have all of the solutions!",
        "Why is it impossible to starve in the desert? Because of all the sand which is there!",
        "What did the cheese say when it looked in the mirror? Halloumi!",
        "Why did the developer go broke? He used up all his cache.",
        "Did you know ants are the only animals that don't get sick? They have little antibodies.",
        "Why did the donut go to the dentist? To get a filling.",
        "What do you call a bear with no teeth? A gummy bear!",
        "What does a vegan zombie like to eat? Graaains.",
        "What do you call a dinosaur with only one eye? A Do-you-think-he-saw-us!",
        "Why should you never fall in love with a tennis player? To them love means NOTHING!",
        "What did the full glass say to the empty glass? You look drunk.",
        "What's a potato's favorite form of transportation? The gravy train.",
        "What did one ocean say to the other? Nothing, they just waved.",
        "What did the right eye say to the left eye? Honestly, between you and me something smells.",
        "What do you call a dog that's been run over by a steamroller? Spot!",
        "What's the difference between a hippo and a zippo? One's pretty heavy and the other's a little lighter.",
        "Why don't scientists trust atoms? They make up everything."
    ]

#def showjoke picks a random joke and puts it on the screen
def showjoke():
    global currentjoke
    jokenum = random.randint(1, len(jokelist)) #new variable storing the joke number, so we can display it on the screen
                                                #len counts how many jokes are in jokelist
    currentjoke = jokelist[jokenum - 1]        #jokenum-1 because python starts counting from 0, so 1-35 jokes = 0-34 jokes for python
    
    # Updates the text on the Canvas 
    joke_canvas.itemconfig(joke_text, text=currentjoke)
    joke_canvas.itemconfig(jokenum_text, text=f"Joke {jokenum} of {len(jokelist)}")

#def savejoke saves the current joke to a text file
def savejoke():
    with open("savedjokes.txt", "a") as file: #with is a python keyword for file handling, open is also a function that makes this txt file permanently save it. and a appends ot
        file.write(currentjoke + "\n") #write is command that type s into that file and currentjoke as we know it grabs whatever joke is on the screen and /n makes a new line to add th newly saved joke
    messagebox.showinfo("Saved", "Joke saved to savedjokes.txt")

#main window
root = Tk()
root.title('joke generator')
root.geometry('450x750') 
root.resizable(False, False)

folder = os.path.dirname(os.path.abspath(__file__))

#2 frames
menuframe = Frame(root)
jokeframe = Frame(root)
for f in (menuframe, jokeframe):
    f.place(x=0, y=0, width=450, height=750)

#widgets for MENU FRAME
BG1image = ImageTk.PhotoImage(Image.open(os.path.join('assets', 'bg1.png')).resize((450, 750)))

# Creating a Canvas for Page 1 
menu_canvas = Canvas(menuframe, width=450, height=750, bd=0, highlightthickness=0)
menu_canvas.pack(fill="both", expand=True)
menu_canvas.create_image(0, 0, image=BG1image, anchor="nw")

# Draw text directly on the canvas 
menu_canvas.create_text(225, 330, text="Joke Generator", font=('Arial', 26, 'bold'), fill='white')
menu_canvas.create_text(225, 370, text="35 curated jokes ready to deal", font=('Arial', 12), fill='#a0b2c6')

#button
Button(menuframe, text="Start", width=22, height=2, font=('Arial', 14, 'bold'),
       fg='white', bg='#27a9a5', activebackground='#27a9a5', activeforeground='white',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=startjokes).place(relx=0.5, rely=0.58, anchor=CENTER)
Button(menuframe, text="Quit", width=22, height=2, font=('Arial', 14, 'bold'),
       fg='white', bg='#e94b63', activebackground='#e94b63', activeforeground='white',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=lambda: root.destroy()).place(relx=0.5, rely=0.68, anchor=CENTER)

#WIDGETS JOEK FRAME
bg2_img = ImageTk.PhotoImage(Image.open(os.path.join('assets', 'bg2.png')).resize((450, 750)))

# now creating a Canvas for Page 2
joke_canvas = Canvas(jokeframe, width=450, height=750, bd=0, highlightthickness=0) #borderwdith and highlightthickness to 0 to make it more seamless
joke_canvas.pack(fill="both", expand=True)
joke_canvas.create_image(0, 0, image=bg2_img, anchor="nw")

# Drawing the heading
joke_canvas.create_text(225, 80, text="Random Joke", font=('Arial', 22, 'bold'), fill='white')

# Draw the Joke Box background (Change fill color here if you want)
joke_canvas.create_rectangle(25, 200, 425, 380, fill="#2E1E53", outline='')

# Create the text variables for the joke and joke number (these get updated in showjoke)
joke_text = joke_canvas.create_text(225, 260, text="", font=('Arial', 14, 'bold'), fill='#f6f4ee', width=360, justify="center")
jokenum_text = joke_canvas.create_text(225, 350, text="", font=('Arial', 10, 'bold'), fill='#a0b2c6')

# Buttons for JOKE FRAME
Button(jokeframe, text="New Joke", width=22, height=2, font=('Arial', 14, 'bold'),
       fg='white', bg='#27a9a5', activebackground='#27a9a5', activeforeground='white',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=showjoke).place(relx=0.5, rely=0.65, anchor=CENTER)
Button(jokeframe, text="Save Joke", width=22, height=2, font=('Arial', 14, 'bold'),
       fg='black', bg='#f2b134', activebackground='#f2b134', activeforeground='black',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=savejoke).place(relx=0.5, rely=0.75, anchor=CENTER)
Button(jokeframe, text="Main Menu", width=22, height=2, font=('Arial', 14, 'bold'),
       fg='white', bg='#e94b63', activebackground='#e94b63', activeforeground='white',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=displaymenu).place(relx=0.5, rely=0.85, anchor=CENTER)

displaymenu()
root.mainloop()