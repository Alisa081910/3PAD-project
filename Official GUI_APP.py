#Author: Alisa Taele
#Date: to be entered reminder!
#Purpose: Welcome Screen 3 - Maths Game 

#GUI Libraries
#- - - - - - - 
import tkinter as tk#Main Library: used to build GUI windows, buttons, labels etc.
import PIL#Pillow Library: used for images (open, resize, edit)
from PIL import Image, ImageTk#Image: allow open and edit Images used
#ImageTk: convert images into Tkinter format to be used inside GUI window
from tkinter import messagebox#Messagebox: used to show popup windows such as alerts, warning, information etc

root = tk.Tk()#root - Main Window of GUI Program
root.geometry("700x450") #Main Window Size
             #Width | Height
root.title("Welcome Screen - Light Green")# Main Window Title

#--------------------------------------
#Functions for Signup and Login Buttons
#--------------------------------------
window = tk.Frame(root)
window.pack(fill="both", expand=True)

#--------------------------------------
#   DIFFERENT WINDOWS FOR GUI APP
#--------------------------------------

frame1 = tk.Frame(root, bg="#E3FAE3")
frame2 = tk.Frame(root, bg="#E3FAE3")
frame3 = tk.Frame(root, bg="#E3FAE3")

#For loop to indicate structured size (height/width) of Main Window for all 3 frames
for frame in (frame1, frame2, frame3):
    frame.place(relx=0, rely=0, relwidth=1, relheight=1)


#- - - - - - - - - -
#Window 1 - Function
#- - - - - - - - - -
def show_frame1():
    frame1.tkraise()
    
#- - - - - - - - - -
#Window 2 - Function
#- - - - - - - - - -
def show_frame2():
    username = username_entry.get()#collect and store username_entry into an new variable named "username"
    password = password_entry.get()#collect and store password_entry into an new variable named "password"

    #if condition (1): 
    if username == "":  #if user leaves (username_entry) entry box empty 
        tk.messagebox.showinfo("Incorrect", "Please type your username")
        #Message: notifying user of the error that has occured!
        return#screen returns and remains open on main window of GUI program
    
    #if condition (2): 
    if password == "":#if user leaves (password_entry) entry box empty
        tk.messagebox.showinfo("Incorrect", "Please type your password")
        #Message: notifying user of the error that has occured!
        return#screen returns and remains open on main window of GUI program


    frame2.tkraise()
    
#- - - - - - - - - -
#Window 3 - Function
#- - - - - - - - - -
def show_frame3():
    frame3.tkraise()
    
    

#--------------------------------------
#   Label - Heading Welcome Screen
#--------------------------------------

Heading = tk.Label(frame1, #Main Window Initialized
                   text="Welcome Screen",#Text: to be displayed inside Label
                   font=('Gentium Basic bold', 30))#Text: Font and Size
Heading.place(x=220, y=20)#Label Position
            #x=horizontal position | y = veritcal position



#--------------------------------------
#Functions for Signup and Login Buttons
#--------------------------------------

#* * * * * * * * * * * * * * * * * * * 
#           Signup Function
#* * * * * * * * * * * * * * *  * * * * 
def Sign_up():
    #Messagebox: pop-up window to inform user of what has happened after they "Sign up"
    tk.messagebox.showinfo("Sign-up", "Redirecting to Sign Up Page...")

    
#* * * * * * * * * * * * * * * * * * * 
#           Login_action Function
#* * * * * * * * * * * * * * *  * * * * 
def Login_action():
    username = username_entry.get()#collect and store username_entry into an new variable named "username"
    password = password_entry.get()#collect and store password_entry into an new variable named "password"

    #if condition (1): 
    if username == "":  #if user leaves (username_entry) entry box empty 
        tk.messagebox.showinfo("Incorrect", "Please type your username")
        #Message: notifying user of the error that has occured!
        return#screen returns and remains open on main window of GUI program
    
    #if condition (2): 
    if password == "":#if user leaves (password_entry) entry box empty
        tk.messagebox.showinfo("Incorrect", "Please type your password")
        #Message: notifying user of the error that has occured!
        return#screen returns and remains open on main window of GUI program
    
    #Successful message - shows pop-up window to user that they have succesfully logged in as "username" shown as well 
    tk.messagebox.showinfo("Successful!", f"Logging in as: {username}")


#- - - - - - - - -
#Label - Username
#- - - - - - - - -
username = tk.Label(frame1,#Main window initialized
                    text="Username: ",#Text: to be displayed inside Label "Username: "
                    font=('Gentium Basic', 20),#Text: Font and Size
                    relief="solid",#Border Style for Label
                    height=2,#Height of Label
                    width=9)#Width of Label
username.place(x=100, y=130)#Label Position
            #x=horizontal position | y = veritcal position for username - Label

#- - - - - - - - -
#Label - Password
#- - - - - - - - -
password = tk.Label(frame1,#Main window initialized
                    text="Password: ",#Text to display inside Label "Password: "
                    font=('Gentium Basic', 20),#Text: Font and Size
                    relief="solid",#Border Style for Label
                    height=2,#Height of Label
                    width=9)#Width of Label
password.place(x=100, y=250)#Label Position
            #x=horizontal position | y = veritcal position for password - Label

#- - - - - - - - - - - 
#Entry Box - Username
#- - - - - - - - - - -
username_entry = tk.Entry(frame1,#Main window initialized
                 font=("Gentium Basic", 20),#Text: Font and Size
                 width=25,#Width of Label
                 borderwidth=4)#Border Width of Label
username_entry.place(x=280,y=135)#Entry Box Position
            #x=horizontal position | y = veritcal position : for username_entry (Entry Box)

#- - - - - - - - - - -
#Entry-Box - Password
#- - - - - - - - - - -
password_entry = tk.Entry(frame1,#Main window initialized
                 font=("Gentium Basic", 20),#Text: Font and Size
                 width=25,#Width of Label
                 borderwidth=4,#Border Width of Label
                 show="*")#Hide password by using "*" instead of Text
password_entry.place(x=280,y=253)#Entry Box Position
            #x=horizontal position | y = veritcal position : for username_entry (Entry Box)

#- - - - - - - - - - -
#Button1 - Signup
#- - - - - - - - - - -
Signup = tk.Button(frame1,#Main window initialized
                  text="Signup",#Text to be displayed inside Button
                  font=("Gentium Basic", 15),#Text: Font and Size
                  width=8,#Width of Button
                  relief="solid",#Button Style 
                  height=1,#Height of Button
                  command=Sign_up)#Command: Used to call Sign_up Function 
Signup.place(x=170, y=370)#Button Position
            #x=horizontal position | y = veritcal position : for Signup - Button

#- - - - - - - - - - -
#Button2 - Login
#- - - - - - - - - - -
Login = tk.Button(frame1,#Main window initialized
                  text="Login",#Text to be displayed inside Button
                  font=("Gentium Basic", 15),#Text: Font and Size
                  width=8,#Width of Button
                  height=1,#Button Style
                  relief="solid",#Height of Button
                  command=show_frame2)#Command: Used to show 2nd Window for Different Levels
Login.place(x=390, y=370)#Button Position
            #x=horizontal position | y = veritcal position : for Login_action - Button

#- - - - - - - - - - - - - - - - - - - - - - - - -
#Background Colors for all labels and main window 
#- - - - - - - - - - - - - - - - - - - - - - - - -
Login.configure(bg="#ffffff")#Login Button - Background Color
Signup.configure(bg="#ffffff")#Signup Button - Background Color
password_entry.configure(bg="#ffffff")#password_entry: Entry Box - Background Color
username_entry.configure(bg="#ffffff")#username_entry: Entry Box - Background Color
password.configure(bg="#ffffff")#password Label - Background Color
username.configure(bg="#ffffff")#Username Label - Background Color
Heading.configure(bg="#E3FAE3")#Heading Label - Background Color
root.configure(bg="#E3FAE3")#root (Main Window) - Background Color



#---------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------


#- - - - - - - - - - - - - - - - - - - - - - - - -
#           Different Levels Window - 2
#- - - - - - - - - - - - - - - - - - - - - - - - -
#Label - contains main Heading "Different Levels"
label = tk.Label(frame2, text="Different Levels", font=('Gentium Basic', 30))
label.place(x=220,y=40)#Position of Label

#Button - Home
button = tk.Button(frame2, text="Home", font=("Gentium Basic", 20), borderwidth=2, command=show_frame1)
button.place(x=50, y=40)

#Label1 - Easy Level
Easy_Button = tk.Button(frame2,text="EASY", font=('T', 10), width=20, height=5, borderwidth=2, command=show_frame3)
Easy_Button.place(x=100, y=150)

#Label2 - Medium Level
Medium_button = tk.Button(frame2,text="MEDIUM", font=('Gentium Basic', 10), width=20, height=5, borderwidth=2)
Medium_button.place(x=300, y=150)

#Label3 - Hard Level 
Hard_Button = tk.Button(frame2,text="HARD", font=('Gentium Basic', 10), width=20, height=5, borderwidth=2)
Hard_Button.place(x=510, y=150)

#load Image file 1 - Easy Star
img_file = tk.PhotoImage(file="easy_star2.png", height=26)
star_image = tk.Label(frame2, image=img_file, borderwidth=0)
star_image.place(x=130, y=200)

#load Image file 1 - Medium Star
img_file2 = tk.PhotoImage(file="medium_star.png", height=26)
medium_star = tk.Label(frame2, image=img_file2, borderwidth=0)
medium_star.place(x=335, y=200)

#load Image file 1 - Hard Star
img_file3 = tk.PhotoImage(file="hard_star3.png", height=26)
hard_star = tk.Label(frame2, image=img_file3, borderwidth=0)
hard_star.place(x=540, y=200)

#Main Background color 
label.config(bg="#E3FAE3")
Easy_Button.config(bg="#ffffff")
Medium_button.config(bg="#ffffff")
Hard_Button.config(bg="#ffffff")

button.config(bg="#ffffff", fg="#000000")

#---------------------------------------------------------------------------------------------
#                               Window 3 - Easy Mode
#---------------------------------------------------------------------------------------------

#declar clear message
def define():   
    msg_label.config(text="")
    
#Functions
def Exit():
    messagebox.showinfo("Exit", "Closing Window...")

def show_username():
    username

def Submit():

     
     #Equation: 6/2(1+2) = 9
     numerator = 6
     divisor = 2
     first_num_paranthesis = 1
     second_num_paranthesis = 2 

     #Equation inside varilable - result
     result  = numerator/divisor*(first_num_paranthesis+second_num_paranthesis)
     result = float(result)
                                                                          
     answer = User_answer.get()

     

    #Check if user does not enter an Number
     #if answer.isdigit() == False:
      #msg_label.config(text="Please, enter a number!")
      #return


        
     #Check submitted answer
     if answer == result:
         msg_label.config(text="Correct Answer! " + str(result))
     else:
        msg_label.config(text="Incorrect answer!")


# message Label - show message to user
msg_label = tk.Label(frame3, text = "", font = ("Gentium Basic bold", 13))
msg_label.place(x=500, y=230)

#1. Back button
back_button = tk.Button(frame3,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame1)
back_button.place(x=20, y=10)


#3. Username Label
Username = tk.Label(frame3,text="Username",
                       font=("Gentium Basic",10),
                       borderwidth=0,
                       width=7)
Username.place(x=510, y=10)

#4. Easy mode label
Easy_mode = tk.Label(frame3,
                       text="Easy mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Easy_mode.place(x=475, y=15)

#5. Star Image - horizontal
display_img = tk.PhotoImage(file="level2star.png")
mode_image = tk.Label(frame3,image=display_img)
mode_image.place(x=34, y=70)

#6. equation & equal sign
question = tk.Label(frame3, text="Solve this equation", font=('Gentium Basic', 30))
question.place(x=150,y=65)#Position of Label

display_img2 = tk.PhotoImage(file="Question 4- Easy.png")
equation = tk.Label(frame3,image=display_img2)
equation.place(x=136, y=135)


#Equals sign
Equal = tk.Label(frame3, text="=", font=('Gentium Basic', 50))
Equal.place(x=490, y=155)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame3,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)

#7. Entry - Answer User Input
User_answer = tk.Entry(frame3,
                 font=("Gentium Basic", 13),
                 width=10,
                 borderwidth=4,
                )
User_answer.place(x=540, y=180)

#8. Submit button - position: center
submit = tk.Button(frame3,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                       command=Submit)
submit.place(x=240, y=350)


#9. Exit button
exit_button = tk.Button(frame3,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

msg_label.config(bg="#E3FAE3")
exit_button.config(bg="#E3FAE3")
User_answer.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
question.config(bg="#E3FAE3")
Equal.config(bg="#E3FAE3")
Easy_mode.config(bg="#E3FAE3")
back_button.config(bg="#E3FAE3")
root.configure(bg="#E3FAE3", borderwidth=10)

frame1.tkraise()

root.resizable(False, False)
root.mainloop()#Keep main window open until user decides to close the window of the program
