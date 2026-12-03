#importing tkinter and all other modules
import os
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from PIL import Image, ImageTk

#GLOBAL VARIABLES
students = []

#FUNCTIONS

def loaddata():
    global students
    students = []
    try:                                            #starts a try block to catch anu errors so code wont crash
        with open("studentmarks.txt", "r") as file: #opening the text file in read mode with r
            lines = file.readlines()                #reading all lines from the file and storing them in a list called lines
            numstudents = int(lines[0].strip())     #grabs first line which has total number of students and removes all spaces and converts it to an integer
            
            for i in range(1, numstudents + 1):      #looping through rest of rest of lines we start at 1 bec index 0 was total number
                line = lines[i].strip()              #grabbing a specific line to remove any hidden spaces
                if line:
                    parts = line.split(",")          #splitting the line whenever theres a coma and turns it into a list
                    student = {                      #dictionary for student data
                        "code": parts[0].strip(),         
                        "name": parts[1].strip(),
                        "c1": int(parts[2].strip()),
                        "c2": int(parts[3].strip()),         #here each line grabs a specific part of the list and removes spaces 
                        "c3": int(parts[4].strip()),
                        "exam": int(parts[5].strip())
                    }
                    students.append(student)             #to add the new student distionary to our list
    except FileNotFoundError:
        messagebox.showerror("Error", "studentmarks.txt not found. Please create it.")

def savedata():                                       #defines function towrite data back to the text file
    with open("studentmarks.txt", "w") as file:       #uses open to open the file and w for write mode
        file.write(str(len(students)) + "\n")          #uses len to get the number of students and writes it to the first line of the file
        for s in students: #looping through students
            line = f"{s['code']},{s['name']},{s['c1']},{s['c2']},{s['c3']},{s['exam']}\n"  #using f-string to rebuild text file how it was originally arranged comma seperated
            file.write(line) #writing students line in file

def calculatepercentage(student):                            #defining this function to calculate the percentage of a student, adds up all there coursework grades and gets the % from
    total = student["c1"] + student["c2"] + student["c3"] + student["exam"]
    return (total / 160) * 100

def getgrade(percentage):                                      #takes a percentage and returns a letter grade based 
    if percentage >= 70: return "A"
    elif percentage >= 60: return "B"
    elif percentage >= 50: return "C"
    elif percentage >= 40: return "D"
    else: return "F"

def clearcontrols():    #clears all controls after being used                                
    for widget in controlswidgets:                 #loops through a list created later called controlwdigets, basically holds the search bars and buttons placed on banner
        widget.destroy()                            #deletes widgeth from screen 
    controlswidgets.clear()                        #emtpies the list so other widgets can be added

# --- CUSTOM TABLE BUILDER ---
def buildcustomtable(parent, datalist):   #this is to avoid overlapping of widgets  
    for widget in parent.winfo_children():          #finds all widgets that are children of the parent frame and removes them to avoid overlapping
        widget.destroy()                            #and then they get deleted
        
    headers = ["Code", "Student Name", "Coursework", "Exam", "Overall", "Grade"] #two lists holding the text for top row and how wide each column should be
    widths = [10, 22, 14, 14, 14, 10]
    
    for i, (h, w) in enumerate(zip(headers, widths)):  #looping both lists at same time and creating a label for each header and placing it in the correct column i= column, h and w height width
        label = Label(parent, text=h, font=('Arial', 11, 'bold'), bg='#111827', fg='#a0b2c6', width=w, anchor=W)
        label.grid(row=0, column=i, padx=5, pady=(10, 15), sticky=W)   #placing label at row 0, using sticky W to force text to left edge of grid
        
    for rowindex, s in enumerate(datalist):             #rowindex is index of row, using emurate again to loop through all lists
        courseworktotal = s["c1"] + s["c2"] + s["c3"]
        percentage = calculatepercentage(s)
        grade = getgrade(percentage)
        
        vals = [s["code"], s["name"], f"{courseworktotal}/60", f"{s['exam']}/100", f"{percentage:.2f}%", grade] #values for each row, creating a list of values to display in the table for each student, formatting the percentage to 2 decimal places
        
        for columnindex, (v, w) in enumerate(zip(vals, widths)):      #looping throw values and widths using enumerate to get the index of the column, v is value, w is width
            label = Label(parent, text=v, font=('Arial', 11), bg='#111827', fg='white', width=w, anchor=W)
            label.grid(row=rowindex + 1, column=columnindex, padx=5, pady=5, sticky=W) #+1 here cuz row 1 is taken by headers

# PAGE SWITCHER
def switchpage(pageframe, title, subtitle):   #hiding these pages when switching to a new page, and updating the heading and subheading text to stop overlap of wdigets
    pagetable.pack_forget()                   #pack forget does that
    pagesearch.pack_forget()
    pageadd.pack_forget()
    pageupdate.pack_forget()
    
    topheading.config(text=title)
    topsub.config(text=subtitle)
    clearcontrols()
    
    banlabel.lift()
    topheading.lift()
    topsub.lift()
    
    pageframe.pack(fill=BOTH, expand=True, padx=20, pady=0, anchor="n") #SHOWS only the page that is passed to the function, fills the container frame and expands to fit the available space

# 1. VIEW ALL
def viewall():
    loaddata()                        #calls loaddata, checks if students exist and switches to pagetable,updates headers abd calls build customtable
    if not students: return
    switchpage(pagetable, "All Student Records", f"{len(students)} Students")
    buildcustomtable(pagetable, students)

# 2. VIEW INDIVIDUAL
def viewindividual():      #creates a search bar and button to search for a student by name or code, calls doindividualsearch when button is clicked
    loaddata()
    switchpage(pagesearch, "Individual Student Lookup", "Search by name or code.") #hiding other pages and udpadtes the banner text and shows pagesearch frame
    
    label = Label(banlabel, text="Search:", font=('Arial', 12, 'bold'), bg='#0b1120', fg='white')
    label.place(x=20, y=110)
    label.lift()            #forcing text to be on top of the banner image, so it is visible
    
    entry = Entry(banlabel, font=('Arial', 12), width=30, bg='#1f2937', fg='white', insertbackground='white', relief=FLAT, bd=0, highlightthickness=0) #creates text box for entry, insert background makes the blinking typing cursor white, relief flat removes the border,bd 0 and highlightthickness 0 removes the border around the entry box
    entry.place(x=90, y=105, height=30)
    entry.lift()
    
    button = Button(banlabel, text="Find Student", font=('Arial', 10, 'bold'), bg='#27a9a5', fg='white', relief=FLAT, command=lambda: doindividualsearch(entry.get()))
    button.place(x=340, y=105, height=30)
    button.lift()
    
    controlswidgets.extend([label, entry, button]) #adding these widgets to the controlswidgets list so they can be cleared when switching pages
    for widget in pagesearch.winfo_children():
        widget.destroy()

def doindividualsearch(search):     #searches for a student by name or code, displays their details if found, otherwise shows a messagebox saying not found
    if not search: return
    for widget in pagesearch.winfo_children():
        widget.destroy()
    
    found = False                    #creating flag to track the student, for loop checks all studnets and .lower converts both search text and data to lowercase so search is case insesnitive
    for s in students:
        if search.lower() == s["code"].lower() or search.lower() in s["name"].lower(): #checking if search text exists anywhere in students name
            found = True
            courseworktotal = s["c1"] + s["c2"] + s["c3"]
            percentage = calculatepercentage(s)
            grade = getgrade(percentage)
            
            cardtop = Frame(pagesearch, bg='#1E293B', padx=15, pady=15)
            cardtop.pack(fill=X, pady=(0, 15))
            
            Label(cardtop, text=f"Student Code: {s['code']}", bg='#1E293B', fg='#a0b2c6', font=('Arial', 11)).pack(anchor=NW)
            Label(cardtop, text=s['name'], bg='#1E293B', fg='white', font=('Arial', 20, 'bold')).pack(anchor=NW, pady=(5, 0))
            
            labelgrade = Label(cardtop, text=f"Grade {grade} ({percentage:.2f}%)", bg='#1E293B', fg='#f2b134', font=('Arial', 16, 'bold'))
            labelgrade.place(relx=1.0, rely=0.5, anchor=E, x=-15)

            cardsrow = Frame(pagesearch, bg='')   #creating a container frame below top car whichll hold 3 smaller cards side by side
            cardsrow.pack(fill=X)
            
            def makedatacard(parent, title, value, subtext=""): #this is a helper function inside function cuz we need to draw 3 identical cards, takes parent frame, title, value and optional subtext as arguments
                card = Frame(parent, bg='#1E293B', padx=15, pady=15)
                card.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 10)) #slide=left stacks the cards, and fill and expand forces the to stretch and share screen equally
                Label(card, text=title, bg='#1E293B', fg='#a0b2c6', font=('Arial', 10)).pack(anchor=NW)
                Label(card, text=value, bg='#1E293B', fg='white', font=('Arial', 16, 'bold')).pack(anchor=NW, pady=(5, 0))
                if subtext:
                    Label(card, text=subtext, bg='#1E293B', fg='#a0b2c6', font=('Arial', 10)).pack(anchor=NW, pady=(5, 0))

            makedatacard(cardsrow, "Coursework", f"{courseworktotal} / 60", f"{(courseworktotal/60)*100:.1f}%")  #here calling the helper function 3 times, passing in data for coursework,exam, and combined total. :if formats the number to 1 decimal
            makedatacard(cardsrow, "Exam Score", f"{s['exam']} / 100", f"{s['exam']}%")
            makedatacard(cardsrow, "Combined Total", f"{courseworktotal + s['exam']} / 160", "Overall Score")
            return      #returns from function if student is found, no need to check remaining list
    messagebox.showinfo("Not Found", "Student not found.")

# 3. HIGHEST MARK
def highestmark():
    loaddata()
    if not students: return
    highest = max(students, key=calculatepercentage) #max is pythons funciton to find largest item, python goes through each student in the list and calls calcpercentage to get their percentage, and returns the student with the highest percentage
    switchpage(pagetable, "Highest Mark", f"Top Student: {highest['name']}") #Now caling switchpage to hide eveerything below table, and updating the banner, and f string to display name under subtitle
    buildcustomtable(pagetable, [highest])

# 4. LOWEST MARK
def lowestmark(): #for this same as highest mark
    loaddata()
    if not students: return
    lowest = min(students, key=calculatepercentage) 
    switchpage(pagetable, "Lowest Mark", f"Lowest Student: {lowest['name']}")
    buildcustomtable(pagetable, [lowest])

# 5. SORT RECORDS 
def sortrecords(): 
    loaddata()
    switchpage(pagetable, "Sort Records", "Select an option to sort.")
    
    label = Label(banlabel, text="Sort By:", font=('Arial', 12, 'bold'), bg='#0b1120', fg='white')
    label.place(x=20, y=110)
    label.lift()
    #creating a combobox below, ttk is required as we imported and u cant type in it cuz of readonly state
    combo = ttk.Combobox(banlabel, values=["Ascending", "Descending"], state="readonly", font=('Arial', 11), width=15)
    combo.place(x=90, y=105, height=30)
    combo.lift()
    combo.set("Ascending") #default text selected as ascending 
    combo.bind("<<ComboboxSelected>>", lambda e: dosort(combo.get())) #combobind attaches an event listener it waits for something to happen, comboboxslected is the event that triggers when user click an option
                                                                     #when e' the event happens it runs dsort function an grabs the selected text from box combo.get
    controlswidgets.extend([label, combo]) #and clearing
    dosort("Ascending")

def dosort(order): #do sort function accepts the order which will be ascedning or descending, and sorts the students list based on their percentage using the calcpercentage function as the key for sorting
    if not students: return
    reverseorder = True if order == "Descending" else False #ternary operator to set reverseorder to True if order is Descending, otherwise False, if user picks descnding reverse order becomes true and false otherwise
    sortedstudents = sorted(students, key=calculatepercentage, reverse=reverseorder) # heres what makes function work sorting students list through calcpercentage based on their math resurt, if result order true = descending. and if false = ascending
    buildcustomtable(pagetable, sortedstudents) #sorted list to our table builder function and screen instantly updates new order

# 6. ADD RECORD
def addrecord(): 
    loaddata()
    switchpage(pageadd, "Add New Record", "Enter the details below to add a student.")
    for widget in pageadd.winfo_children():
        widget.destroy()

    formbox = Frame(pageadd, bg='#1E293B', padx=20, pady=20, bd=0, highlightthickness=0) #the 2nd box inside 
    formbox.pack(pady=10)
 #these all create the labels and entry boxes for the form, and place them in a grid layout, sticky W makes sure the text is aligned to the left, pady adds vertical padding between rows, ipady adds internal padding inside the entry box, padx adds horizontal padding between columns
    Label(formbox, text="Student Code:", font=('Arial', 12), bg='#1E293B', fg='white').grid(row=0, column=0, sticky=W, pady=8)
    ecode = Entry(formbox, font=('Arial', 12), width=30, bg='#111827', fg='white', insertbackground='white', relief=FLAT, bd=0, highlightthickness=0)
    ecode.grid(row=0, column=1, pady=8, ipady=4, padx=20)
    
    Label(formbox, text="Student Name:", font=('Arial', 12), bg='#1E293B', fg='white').grid(row=1, column=0, sticky=W, pady=8)
    ename = Entry(formbox, font=('Arial', 12), width=30, bg='#111827', fg='white', insertbackground='white', relief=FLAT, bd=0, highlightthickness=0)
    ename.grid(row=1, column=1, pady=8, ipady=4, padx=20)
    
    Label(formbox, text="Coursework 1 (/20):", font=('Arial', 12), bg='#1E293B', fg='white').grid(row=2, column=0, sticky=W, pady=8)
    ec1 = Entry(formbox, font=('Arial', 12), width=30, bg='#111827', fg='white', insertbackground='white', relief=FLAT, bd=0, highlightthickness=0)
    ec1.grid(row=2, column=1, pady=8, ipady=4, padx=20)
    
    Label(formbox, text="Coursework 2 (/20):", font=('Arial', 12), bg='#1E293B', fg='white').grid(row=3, column=0, sticky=W, pady=8)
    ec2 = Entry(formbox, font=('Arial', 12), width=30, bg='#111827', fg='white', insertbackground='white', relief=FLAT, bd=0, highlightthickness=0)
    ec2.grid(row=3, column=1, pady=8, ipady=4, padx=20)
    
    Label(formbox, text="Coursework 3 (/20):", font=('Arial', 12), bg='#1E293B', fg='white').grid(row=4, column=0, sticky=W, pady=8)
    ec3 = Entry(formbox, font=('Arial', 12), width=30, bg='#111827', fg='white', insertbackground='white', relief=FLAT, bd=0, highlightthickness=0)
    ec3.grid(row=4, column=1, pady=8, ipady=4, padx=20)
    
    Label(formbox, text="Exam Score (/100):", font=('Arial', 12), bg='#1E293B', fg='white').grid(row=5, column=0, sticky=W, pady=8)
    eexam = Entry(formbox, font=('Arial', 12), width=30, bg='#111827', fg='white', insertbackground='white', relief=FLAT, bd=0, highlightthickness=0)
    eexam.grid(row=5, column=1, pady=8, ipady=4, padx=20)
     #button to create the  add to studnet list and save to the txt file
    def submit():
        try:     #try to block errors and we use append for  adding new student to list(reminder: ecode and ename are entry code,name and ec=examcourse)
            students.append({"code": ecode.get(), "name": ename.get(), "c1": int(ec1.get()), "c2": int(ec2.get()), "c3": int(ec3.get()), "exam": int(eexam.get())})
            savedata()
            messagebox.showinfo("Success", "Student added!")
            viewall()
        except:
            messagebox.showerror("Error", "Invalid input.")
            
    Button(formbox, text="Add to Database", font=('Arial', 12, 'bold'), bg='#27a9a5', fg='white', relief=FLAT, cursor='hand2', command=submit).grid(row=6, column=0, columnspan=2, pady=(15, 0), ipady=6, sticky=EW)

# 7. DELETE RECORD
def deleterecord(): 
    loaddata()
    switchpage(pagetable, "Delete Record", "Search for a student, then click Delete.")
    
    label = Label(banlabel, text="Delete:", font=('Arial', 12, 'bold'), bg='#0b1120', fg='white')
    label.place(x=20, y=110)
    label.lift()
    
    entry = Entry(banlabel, font=('Arial', 12), width=30, bg='#1f2937', fg='white', insertbackground='white', relief=FLAT, bd=0, highlightthickness=0)
    entry.place(x=90, y=105, height=30)
    entry.lift()
    
    button = Button(banlabel, text="Confirm Delete", font=('Arial', 10, 'bold'), bg='#e94b63', fg='white', relief=FLAT, command=lambda: dodelete(entry.get())) #when this clicked it grabs the text insdie entry box and passes it to dodelete function
    button.place(x=340, y=105, height=30)
    button.lift()
    
    controlswidgets.extend([label, entry, button])
    buildcustomtable(pagetable, students) #drawing ufll table of students

def dodelete(search): #we count how many students there are using len and store it in original count
    if not search: return
    global students
    originalcount = len(students)
    students = [s for s in students if search.lower() != s["code"].lower() and search.lower() not in s["name"].lower()]
    #in above line we basically made a new list of students that only includes students whose name/code dont match  keeps them speperated from one sbeing deleted
    if len(students) < originalcount: #checking if new list is swmaller then original, if it is it knows match was found and deleted
        savedata()                    #and if was it saves it permanently and viewall refreshes screen and if not deleted it just lets us know
        viewall()
        messagebox.showinfo("Success", f"Deleted record(s) matching '{search}'.")
    else:
        messagebox.showinfo("Not Found", "No matching record found.")

# 8. UPDATE RECORD
def updaterecord():
    loaddata()
    switchpage(pageupdate, "Update Record", "Search to load data, then update.")
    for widget in pageupdate.winfo_children():
        widget.destroy()
   #search bar on banner
    label = Label(banlabel, text="Search Student:", font=('Arial', 12, 'bold'), bg='#0b1120', fg='white')
    label.place(x=20, y=110)
    label.lift()
    #searchentry creates the  serch srtudent text on banner image
    searchentry = Entry(banlabel, font=('Arial', 12), width=25, bg='#1f2937', fg='white', insertbackground='white', relief=FLAT, bd=0, highlightthickness=0)
    searchentry.place(x=140, y=105, height=30)
    searchentry.lift()
    #creating the form for update details
    formbox = Frame(pageupdate, bg='#1E293B', padx=20, pady=20, bd=0, highlightthickness=0)
    #student code here is now read only but overall structure it follows similar to add record
    Label(formbox, text="Student Code (Read-Only):", font=('Arial', 12), bg='#1E293B', fg='white').grid(row=0, column=0, sticky=W, pady=8)
    upcode = Entry(formbox, font=('Arial', 12), width=30, bg='#1f2937', fg='#a0b2c6', relief=FLAT, bd=0, highlightthickness=0, state='readonly')
    upcode.grid(row=0, column=1, pady=8, ipady=4, padx=20)
    
    Label(formbox, text="Student Name:", font=('Arial', 12), bg='#1E293B', fg='white').grid(row=1, column=0, sticky=W, pady=8)
    upname = Entry(formbox, font=('Arial', 12), width=30, bg='#111827', fg='white', insertbackground='white', relief=FLAT, bd=0, highlightthickness=0)
    upname.grid(row=1, column=1, pady=8, ipady=4, padx=20)
    
    Label(formbox, text="Coursework 1 (/20):", font=('Arial', 12), bg='#1E293B', fg='white').grid(row=2, column=0, sticky=W, pady=8)
    upc1 = Entry(formbox, font=('Arial', 12), width=30, bg='#111827', fg='white', insertbackground='white', relief=FLAT, bd=0, highlightthickness=0)
    upc1.grid(row=2, column=1, pady=8, ipady=4, padx=20)
    
    Label(formbox, text="Coursework 2 (/20):", font=('Arial', 12), bg='#1E293B', fg='white').grid(row=3, column=0, sticky=W, pady=8)
    upc2 = Entry(formbox, font=('Arial', 12), width=30, bg='#111827', fg='white', insertbackground='white', relief=FLAT, bd=0, highlightthickness=0)
    upc2.grid(row=3, column=1, pady=8, ipady=4, padx=20)
    
    Label(formbox, text="Coursework 3 (/20):", font=('Arial', 12), bg='#1E293B', fg='white').grid(row=4, column=0, sticky=W, pady=8)
    upc3 = Entry(formbox, font=('Arial', 12), width=30, bg='#111827', fg='white', insertbackground='white', relief=FLAT, bd=0, highlightthickness=0)
    upc3.grid(row=4, column=1, pady=8, ipady=4, padx=20)
    
    Label(formbox, text="Exam Score (/100):", font=('Arial', 12), bg='#1E293B', fg='white').grid(row=5, column=0, sticky=W, pady=8)
    upexam = Entry(formbox, font=('Arial', 12), width=30, bg='#111827', fg='white', insertbackground='white', relief=FLAT, bd=0, highlightthickness=0)
    upexam.grid(row=5, column=1, pady=8, ipady=4, padx=20)
    #the load data button banner , uses searchentry.get to grab what you typed and loops through all students using IF statement ignoring the case
    def findstudent():
        search = searchentry.get()
        if not search: return
        for s in students:
            if search.lower() == s["code"].lower() or search.lower() in s["name"].lower():
                upcode.config(state='normal')                           #here we unlocked the cokde box temporarily to normal instead of read only
                upcode.delete(0, END); upcode.insert(0, s["code"])      
                upcode.config(state='readonly')
                upname.delete(0, END); upname.insert(0, s["name"])
                upc1.delete(0, END); upc1.insert(0, s["c1"])
                upc2.delete(0, END); upc2.insert(0, s["c2"])
                upc3.delete(0, END); upc3.insert(0, s["c3"])
                upexam.delete(0, END); upexam.insert(0, s["exam"])
                formbox.pack(pady=10) #now data is loaded it packs formbox to scree so user can see it 
                return
        messagebox.showinfo("Not Found", "Student not found.")

    def saveupdate():
        try:
            code = upcode.get()                   #loopinh through students to find matching code and once hes found it breaks

            for s in students:
                if s["code"] == code:
                    s["name"] = upname.get()
                    s["c1"] = int(upc1.get()); s["c2"] = int(upc2.get())
                    s["c3"] = int(upc3.get()); s["exam"] = int(upexam.get())
                    break
            savedata()
            messagebox.showinfo("Success", "Student updated!")
            viewall()
        except:
            messagebox.showerror("Error", "Invalid input.")

    button = Button(banlabel, text="Load Data", font=('Arial', 10, 'bold'), bg='#27a9a5', fg='white', relief=FLAT, command=findstudent)
    button.place(x=360, y=105, height=30)
    button.lift()
    controlswidgets.extend([label, searchentry, button])

    Button(formbox, text="Save Changes", font=('Arial', 12, 'bold'), bg='#27a9a5', fg='white', relief=FLAT, cursor='hand2', command=saveupdate).grid(row=6, column=0, columnspan=2, pady=(15, 0), ipady=6, sticky=EW)


# --- MAIN WINDOW SETUP ---
root = Tk()
root.title('student manager')
root.geometry('1050x700')
root.resizable(False, False)  #preventing user from dragging the corners of window
root.config(bg='#111827')

# LEFT MENU
menuframe = Frame(root, bg='#111827', width=220, height=700, bd=0, highlightthickness=0)
menuframe.pack(side=LEFT, fill=Y) #tells menu to sit on left and strech from top to bottom
menuframe.pack_propagate(False)

Label(menuframe, text="Student Manager", font=('Arial', 16, 'bold'), bg='#111827', fg='white').pack(pady=(20, 5))
Label(menuframe, text="Menu · 8 Actions", font=('Arial', 10), bg='#111827', fg='#a0b2c6').pack(pady=(0, 20))

def makebutton(text, cmd): #helper function to create 8 buttons and anchor="w" alighns text to left side of button
    Button(menuframe, text=text, font=('Arial', 11, 'bold'), width=22, bg='#27a9a5', fg='white', 
           relief=FLAT, bd=0, highlightthickness=0, activebackground='#1f8a87', activeforeground='white', cursor='hand2', 
           anchor="w", padx=10, command=cmd).pack(pady=3, ipady=5)
makebutton("1. View All", viewall)
makebutton("2. View Individual", viewindividual)
makebutton("3. Highest Mark", highestmark)
makebutton("4. Lowest Mark", lowestmark)
makebutton("5. Sort Records", sortrecords)
makebutton("6. Add Record", addrecord)
makebutton("7. Delete Record", deleterecord)
makebutton("8. Update Record", updaterecord)

# RIGHT SIDE
mainframe = Frame(root, bg='#111827', width=830, height=700, bd=0, highlightthickness=0)
mainframe.pack(side=RIGHT, fill=BOTH, expand=True)
mainframe.pack_propagate(False)

try:
    bggraphic = Image.open(os.path.join('assets', 'bgimage.png'))
    bgimg = ImageTk.PhotoImage(bggraphic.resize((830, 700)))
    bglabel = Label(mainframe, image=bgimg, bd=0, highlightthickness=0)
    bglabel.place(x=0, y=0, relwidth=1, relheight=1)
except: pass

# BANNER
bannerframe = Frame(mainframe, bg='#111827', height=160, bd=0, highlightthickness=0)
bannerframe.pack(fill=X, padx=20, pady=10)
bannerframe.pack_propagate(False)

controlswidgets = []

try:
    banraw = Image.open(os.path.join('assets', 'image1.png'))
    banimg = ImageTk.PhotoImage(banraw.resize((790, 160)))
    banlabel = Label(bannerframe, image=banimg, bd=0, highlightthickness=0)
    banlabel.pack(fill=BOTH, expand=True)
except:
    banlabel = Frame(bannerframe, bg='#111827')
    banlabel.pack(fill=BOTH, expand=True)

#  Put text directly in bannerframe, not banlabel
topheading = Label(bannerframe, text="Output Screen", font=('Arial', 20, 'bold'), bg='#0b1120', fg='white', bd=0)
topheading.place(x=20, y=25)
topsub = Label(bannerframe, text="Select an option from the menu", font=('Arial', 10), bg='#0b1120', fg='#a0b2c6', bd=0)
topsub.place(x=22, y=60)

# CONTAINER- creates invisible container below banner to hold 4 main pages
container = Frame(mainframe, bg='', bd=0, highlightthickness=0)
container.pack(fill=BOTH, expand=True, padx=20, pady=0)

# Pre-create pages- this is to stop overlapp
pagetable = Frame(container, bg='#111827', bd=0, highlightthickness=0)
pagesearch = Frame(container, bg='#111827', bd=0, highlightthickness=0)
pageadd = Frame(container, bg='#111827', bd=0, highlightthickness=0)
pageupdate = Frame(container, bg='#111827', bd=0, highlightthickness=0)

viewall()
root.mainloop()