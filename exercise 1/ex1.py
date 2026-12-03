#importing tkinter
import os
import os
from tkinter import *
from tkinter import messagebox 
from PIL import Image, ImageTk #used for banner pics
import random # used to generate random numbers

#GLOBAL VARIABLES 

level = 0
questionnum = 0
attempt = 1
operation = '+'
correctanswer = 0
score = 0

#FUNCTIONS

#def switch brings the chosen frame to front
def switch_to_frame(frame):
    frame.tkraise()

#def display menu shows difficulty menuE
def displaymenu():
    switch_to_frame(menuframe)

#def start quiz runs when difficulty button is clickd
def startquiz(chosenlevel):

    global level, questionnum, score
    level = chosenlevel
    questionnum = 0
    score = 0
    switch_to_frame(quizframe)
    displayproblem()

#random int returns a random number depending on difficulty
def randomint(difficulty):
    if difficulty == 1:
        return random.randint(1,9)
    elif difficulty == 2:
        return random.randint(10,99)
    else:
        return random.randint(1000, 9999)

#decideoperation returns + - randomly
def decideoperation():
    return random.choice(['+', '-'])

#creates a problem and shows to user
def displayproblem():
    global questionnum, attempt, operation, correctanswer
    questionnum += 1
    attempt = 1

    num1 = randomint(level)
    num2 = randomint(level)
    operation = decideoperation()

    if operation == '+':
        correctanswer = num1 + num2
    else:
        correctanswer = num1 - num2

    questionLabel.config(text=f"QUESTION{questionnum} of 10")
    problemLabel.config(text=f"{num1} {operation} {num2} =")
    scoreLabel.config(text=f"Score: {score}")
    answerEntry.delete(0, END)    
    answerEntry.focus()  # moves your mouse ato the answer box so you can tart typing instead of manually moving your mous

#checks the answer and shows a message 
def iscorrect(useranswer, correct, attemptnumber):
    
    if useranswer == correct:
        messagebox.showinfo("correct!", "well done")
        return True
    if attemptnumber == 1:
        messagebox.showwarning("wrong",f"not quite- try again")
    else: 
        messagebox.showerror("wrong", f"the correct answer was {correct}.")
        return False
    
def submitanswer():
    global score, attempt
    try:
        useranswer = int(answerEntry.get())   
    except ValueError:
        messagebox.showerror("Error", "Please enter a whole number.")
        return

    if iscorrect(useranswer, correctanswer, attempt):
        if attempt == 1:
            score += 10
        else:
            score += 5
    elif attempt == 1:
        attempt = 2                 
        answerEntry.delete(0, END)
        return

     # Reaches here if correct, or if wrong on the second attempt
    if questionnum == 10:
        displayresults()
    else:
        displayproblem()


def quitquiz():
    if messagebox.askyesno("Quit", "Are you sure you want to quit?"):
        root.destroy()  

    #shows final score and grade

def displayresults():
        if score > 90:
            grade = "A+"
        elif score >= 80:
            grade = "A"
        elif score >= 70:
            grade = "B"
        elif score >= 60:
            grade = "C"
        elif score >= 50:
            grade = "D"
        else:
            grade = "F"

        gradeLabel.config(text=grade)
        resultLabel.config(text=f"your score: {score} /100\nGrade: {grade}")
        switch_to_frame(resultframe)

#BANNER
#this will open the pic from images folder and put the logo on top left corener 
def makebanner(filename, logowidth):
    picture = Image.open(os.path.join('assets', filename)).convert('RGBA')
    picture = picture.resize((450, round(picture.height * 450 / picture.width)), Image.LANCZOS)
    logo = Image.open(os.path.join('assets', 'math quiz logo horizontol.png')).convert('RGBA')
    logo = logo.crop(logo.getbbox())
    logoheight = round(logo.height * logowidth / logo.width)
    logo = logo.resize((logowidth, logoheight), Image.LANCZOS)
    picture.paste(logo, (14, 14), logo)
    return ImageTk.PhotoImage(picture)


 
    

    
#main window
root = Tk()
root.title('maths quiz')
root.geometry('450x700')
root.resizable(False, False)
root.config(bg='#234567')

folder = os.path.dirname(os.path.abspath(__file__))

#3 frames
menuframe = Frame(root, bg='#234567')
quizframe = Frame(root, bg='#234567')
resultframe = Frame(root, bg='#234567')
for f in (menuframe, quizframe, resultframe):
    f.place(x=0, y=0, width=450, height=700)

#widgets for MENU FRAME
menubanner = makebanner('base image with logo in middle.png', 170) # pictures must be kept in variables
Label(menuframe, image=menubanner, bd=0, highlightthickness=0).pack()
Label(menuframe, text="Choose Difficulty", font=('Segoe UI', 16, 'bold'),
      bg='#234567', fg='white').pack(pady=12)

# lambda lets us pass the level number into startquiz when clicked
# relief=FLAT, bd=0 and highlightthickness=0 remove the outline around the buttons
Button(menuframe, text="1. Easy", width=22, font=('Segoe UI', 12, 'bold'),
       fg='white', bg='#27a9a5', activebackground='#27a9a5', activeforeground='white',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=lambda: startquiz(1)).pack(pady=6, ipady=4)
Button(menuframe, text="2. Moderate", width=22, font=('Segoe UI', 12, 'bold'),
       fg='black', bg='#f2b134', activebackground='#f2b134', activeforeground='black',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=lambda: startquiz(2)).pack(pady=6, ipady=4)
Button(menuframe, text="3. Advanced", width=22, font=('Segoe UI', 12, 'bold'),
       fg='white', bg='#e94b63', activebackground='#e94b63', activeforeground='white',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=lambda: startquiz(3)).pack(pady=6, ipady=4)

#widgets for QUIZ FRAME
# banner picture; the question and score labels are placed on top of it.
# Their background (#08080c) is the same colour as the banner there, so no box shows
quizbanner = makebanner('quiz_banner.png', 100)
quizBannerLabel = Label(quizframe, image=quizbanner, bd=0, highlightthickness=0)
quizBannerLabel.pack()
questionLabel = Label(quizBannerLabel, text="", font=('Segoe UI', 14, 'bold'), bg='#08080c', fg='white')
questionLabel.place(x=225, y=30, anchor=CENTER)
scoreLabel = Label(quizBannerLabel, text="Score: 0", font=('Segoe UI', 12, 'bold'), bg='#08080c', fg='white')
scoreLabel.place(x=436, y=30, anchor=E)

problemLabel = Label(quizframe, text="", font=('Segoe UI', 30, 'bold'), width=12, pady=14,
                     bg='#1a3350', fg='#f6f4ee')
problemLabel.pack(pady=(26, 14))
# the gold border is the Entry's "highlight" ring
answerEntry = Entry(quizframe, font=('Segoe UI', 16, 'bold'), width=22, justify='center',
                    bd=0, bg='#f6f4ee', fg='#1a1a1a', insertbackground='#1a1a1a',
                    highlightthickness=2, highlightbackground='#f2b134', highlightcolor='#f2b134')
answerEntry.pack(pady=10, ipady=6)
answerEntry.bind("<Return>", lambda event: submitanswer()) # Enter key submits too
Button(quizframe, text="Submit", width=22, font=('Segoe UI', 12, 'bold'),
       fg='white', bg='#27a9a5', activebackground='#27a9a5', activeforeground='white',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=submitanswer).pack(pady=8, ipady=4)
Button(quizframe, text="Quit", width=22, font=('Segoe UI', 12, 'bold'),
       fg='white', bg='#e94b63', activebackground='#e94b63', activeforeground='white',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=quitquiz).pack(pady=8, ipady=4)

#widgets for RESULTS FRAME
# same idea as the quiz banner: the labels' background (#0b0b0d) matches the picture
resultsbanner = makebanner('results_banner.png', 170)
resultBannerLabel = Label(resultframe, image=resultsbanner, bd=0, highlightthickness=0)
resultBannerLabel.pack()
Label(resultBannerLabel, text="QUIZ COMPLETE", font=('Segoe UI', 18, 'bold'),
      bg='#0b0b0d', fg='white').place(x=225, y=125, anchor=CENTER)
gradeLabel = Label(resultBannerLabel, text="", font=('Segoe UI', 72, 'bold'),
                   bg='#0b0b0d', fg='#f2b134')
gradeLabel.place(x=225, y=215, anchor=CENTER)
resultLabel = Label(resultframe, text="", font=('Segoe UI', 16, 'bold'), bg='#234567', fg='white')
resultLabel.pack(pady=14)
Button(resultframe, text="Play Again", width=22, font=('Segoe UI', 12, 'bold'),
       fg='white', bg='#27a9a5', activebackground='#27a9a5', activeforeground='white',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=lambda: startquiz(level)).pack(pady=6, ipady=4)
Button(resultframe, text="Main Menu", width=22, font=('Segoe UI', 12, 'bold'),
       fg='black', bg='#f2b134', activebackground='#f2b134', activeforeground='black',
       relief=FLAT, bd=0, highlightthickness=0, cursor='hand2',
       command=displaymenu).pack(pady=6, ipady=4)

displaymenu()
root.mainloop()