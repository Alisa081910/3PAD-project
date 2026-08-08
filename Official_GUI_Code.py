#Author: Alisa Taele
#Date: 
#Purpose: Maths Game 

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

frame1 = tk.Frame(root, bg="#E3FAE3")#Login/Signup Page
frame2 = tk.Frame(root, bg="#E3FAE3")#Different Levels
frame3 = tk.Frame(root, bg="#E3FAE3")#Easy Mode - Question 1
frame4 = tk.Frame(root, bg="#E3FAE3")#Easy Question 2
frame5 = tk.Frame(root, bg="#E3FAE3")#Easy Quation 3
frame6 = tk.Frame(root, bg="#E3FAE3")#Easy Question 4
frame7 = tk.Frame(root, bg="#E3FAE3")#Medium Mode - Question 1
frame8 = tk.Frame(root, bg="#E3FAE3")#Medium Mode - Question 2
#frame9 = tk.Frame(root, bg="#E3FAE3") - #Medium Mode - Question 3
#frame10 = tk.Frame(root, bg="#E3FAE3") - #Medium Mode - Question 4
#frame11 = tk.Frame(root, bg="#E3FAE3") - #Hard Mode - Question 1
#frame12 = tk.Frame(root, bg="#E3FAE3")- #Hard Mode - Question 2
#frame13 = tk.Frame(root, bg="#E3FAE3")#Hard Mode - Question 3
#frame14 = tk.Frame(root, bg="#E3FAE3")#Hard Mode - Question 4
#frame15 = tk.Frame(root, bg="#E3FAE3")#Final ScoreBoard of Quiz 

#For loop to indicate structured size (height/width) of Main Window for all different levels of GUI app
for frame in (frame1, frame2, frame3,
              frame4, frame5, frame6,
              frame7, frame8):
    frame.place(relx=0, rely=0, relwidth=1, relheight=1)


#- - - - - - - - - - - - 
#Window 1 - Main Window
#- - - - - - - - - - - -
def show_frame1():
    frame1.tkraise()
    
#- - - - - - - - - - - - - - - - - - - - 
#Window 2 - Welcome Screen = Login/Signup
#- - - - - - - - - - - - - - - - - - - - 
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
    
#- - - - - - - - - - - - - -
#Window 3 - Easy Question 1
#- - - - - - - - - - - - - -
def show_frame3():
    frame3.tkraise()
    

#- - - - - - - - - - - - - -
#Window 4 - Easy Question 2
#- - - - - - - - - - - - - -
def show_frame4():
    frame4.tkraise()
    
#- - - - - - - - - - - - - -
#Window 5 - Easy Question 3
#- - - - - - - - - - - - - -
def show_frame5():
    frame5.tkraise()

#- - - - - - - - - - - - - -
#Window 6 - Easy Question 4
#- - - - - - - - - - - - - -
def show_frame6():
    frame6.tkraise()

#- - - - - - - - - - - - - - - - - - -
#Window 7 - Medium Mode = Question 2
#- - - - - - - - - - - - - - - - - - - 
def show_frame7():
    frame7.tkraise()
    
#- - - - - - - - - - - - - - - - - - - 
#Window 8 - Medium Mode = Question 2
#- - - - - - - - - - - - - - - - - - -  
def show_frame8():
    frame8.tkraise()

    
    
    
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

#Logo Image - bottom right corner of window

logo_img = tk.PhotoImage(file="final_logo.png")
logo = tk.Label(frame1,image=logo_img, width=80, height=80)
logo.place(x=600, y=360)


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
logo.configure(bg="#E3FAE3")#Heading Label - Background Color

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
Easy_Button = tk.Button(frame2,text="EASY", font=('Gentium Basic', 10), width=20, height=5, borderwidth=2, command=show_frame3)
Easy_Button.place(x=100, y=150)

#Label2 - Medium Level
Medium_button = tk.Button(frame2,text="MEDIUM", font=('Gentium Basic', 10), width=20, height=5, borderwidth=2, command=show_frame7)
Medium_button.place(x=300, y=150)

#Label3 - Hard Level 
Hard_Button = tk.Button(frame2,text="HARD", font=('Gentium Basic', 10), width=20, height=5, borderwidth=2)
Hard_Button.place(x=510, y=150)

#load Image file 1 - Easy Star
img_file = tk.PhotoImage(file="Level_images/easy_star2.png", height=26)
star_image = tk.Label(frame2, image=img_file, borderwidth=0)
star_image.place(x=143, y=207)

#load Image file 1 - Medium Star
img_file2 = tk.PhotoImage(file="Level_images/medium_star.png", height=26)
medium_star = tk.Label(frame2, image=img_file2, borderwidth=0)
medium_star.place(x=343, y=210)

#load Image file 1 - Hard Star
img_file3 = tk.PhotoImage(file="Level_images/hard_star3.png", height=26)
hard_star = tk.Label(frame2, image=img_file3, borderwidth=0)
hard_star.place(x=550, y=210)

#Logo Image - bottom right corner of window
logo_img1 = tk.PhotoImage(file="final_logo.png")
logo1 = tk.Label(frame2,image=logo_img1, width=80, height=80)
logo1.place(x=600, y=360)

#Main Background color 
label.config(bg="#E3FAE3")
Easy_Button.config(bg="#ffffff")
Medium_button.config(bg="#ffffff")
Hard_Button.config(bg="#ffffff")
logo1.config(bg="#E3FAE3")

button.config(bg="#ffffff", fg="#000000")

#---------------------------------------------------------------------------------------------
#                               Window 3 - Easy Mode = Question 1
#---------------------------------------------------------------------------------------------

#declar clear message Function
def define():   
    msg_label.config(text="")
    
#Exit Window Function
def Exit():
    messagebox.showinfo("Exit", "Closing Window...")

def show_username():
    username

#Submit Function
def Submit_Easy1():     
     #Equation: 6/2(1+2) = 9
     numerator = 6
     divisor = 2
     first_num_paranthesis = 1
     second_num_paranthesis = 2 

     #Equation inside varilable - result
     result  = numerator/divisor*(first_num_paranthesis+second_num_paranthesis)
     result = float(result)
     
     answer = User_answer.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
     try:
        num_answer = int(answer)
     except ValueError:
        msg_label1.config(text="Invalid input!")
        return
    


     #Check submitted answer
     if num_answer == result:
        msg_label1.config(text="Correct Answer! " + str(result))
     else:
        msg_label1.config(text="Incorrect answer!")

     #msg_label1.lift()
     
# message Label - show message to user
msg_label1 = tk.Label(frame3, text = "", font = ("Gentium Basics", 13))
msg_label1.place(x=530, y=230)

#1. Back button
back_button = tk.Button(frame3,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame1)
back_button.place(x=20, y=10)

#Message for User
Message = tk.Label(frame3,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message.place(x=185, y=10)

#3. Username Label
Username = tk.Label(frame3,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=10)
Username.place(x=470, y=80)

#4. Easy mode label
Easy_mode = tk.Label(frame3,
                       text="Easy mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Easy_mode.place(x=475, y=15)

#Star Image - horizontal
display_img = tk.PhotoImage(file="Level_images/Easy_lvl.png")
mode_image = tk.Label(frame3,image=display_img)
mode_image.place(x=30, y=70)

# Picture example - equation & equal sign
display_img2 = tk.PhotoImage(file="Question_images/Question1-Easy.png")
equation = tk.Label(frame3,image=display_img2)
equation.place(x=165, y=120)


#Equals Sign
Equal = tk.Label(frame3, text="=", font=('Gentium Basic', 50))
Equal.place(x=480, y=177)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame3,text="Answer",font=("Gentium Basic",15),borderwidth=4, width=13)
Answer.place(x=514, y=150)

#Entry - Answer User Input
User_answer = tk.Entry(frame3,
                 font=("Gentium Basic", 13),
                 width=10,
                 borderwidth=4,
                )
User_answer.place(x=540, y=180)


#Next Question Button
Next_Question = tk.Button(frame3,
                       text="Next",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=7,
                       command=show_frame4)
Next_Question.place(x=540, y=290)


#Submit button - position: center
submit = tk.Button(frame3,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                       command=Submit_Easy1)
submit.place(x=240, y=350)


#Exit button
exit_button = tk.Button(frame3,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

#All Background configurations
msg_label1.config(bg="#E3FAE3")
Message.config(bg="#E3FAE3")
exit_button.config(bg="#E3FAE3")
User_answer.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
Easy_mode.config(bg="#E3FAE3")
back_button.config(bg="#E3FAE3")
Next_Question.config(bg="#E3FAE3")
root.configure(bg="#E3FAE3", borderwidth=10)


#---------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------

#= = = = = = = = = = = =  = = = = = = = = = = = = =  = = = = = = = 
#- - - - - - - - - - - Easy Question 2: - - - - - - - - - - - - - -
#= = = = = = = = = = = =  = = = = = = = = = = = = =  = = = = = = = 
#declar clear message
def define():   
    msg_label.config(text="")
    
#Functions
def Exit():
    messagebox.showinfo("Exit", "Closing Window...")

def show_username():
    username

def Submit_easy2():
    num1 = 6
    num2 = 0.2
    result = num1/num2 #Result for Equation 6 / 0.2
     
    answer = User_answer2.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label2.config(text="Invalid input!")
        return
    

     #Check submitted answer
    if num_answer == result:
        msg_label2.config(text="Correct Answer! " + str(result))
    else:
        msg_label2.config(text="Incorrect answer!")


# message Label - show message to user
msg_label2 = tk.Label(frame4, text = "", font = ("Gentium Basic", 13))
msg_label2.place(x=530, y=230)

#1. Back button
back_button = tk.Button(frame4,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame3)
back_button.place(x=20, y=10)

#Message for User
Message2 = tk.Label(frame4,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message2.place(x=200, y=10)

#Username Label
Username = tk.Label(frame4,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=7)
Username.place(x=470, y=80)

#Easy mode label
Easy_mode = tk.Label(frame4,
                       text="Easy mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Easy_mode.place(x=475, y=15)

#Star Image - horizontal
level2_star = tk.PhotoImage(file="Level_images/Easy_lvl.png")
easy_image = tk.Label(frame4,image=level2_star)
easy_image.place(x=30, y=70)

#Picture of Equation - equation
Question2 = tk.PhotoImage(file="Question_images/Question 2- Easy.png")
equation2 = tk.Label(frame4,image=Question2)
equation2.place(x=165, y=120)


#Equals Sign
Equal1 = tk.Label(frame4, text="=", font=('Gentium Basic', 50))
Equal1.place(x=480, y=177)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame4,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)

#7. Entry - Answer User Input
User_answer2 = tk.Entry(frame4,
                 font=("Gentium Basic", 13),
                 width=10,
                 borderwidth=4,
                )
User_answer2.place(x=540, y=180)

#Next Question Button = Question 3
Next_Question_3 = tk.Button(frame4,
                       text="Next",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=7,
                       command=show_frame5)
Next_Question_3.place(x=540, y=290)


#8. Submit button - position: center
submit = tk.Button(frame4,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                       command=Submit_easy2)
submit.place(x=240, y=350)


#9. Exit button
exit_button = tk.Button(frame4,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

msg_label2.config(bg="#E3FAE3")
exit_button.config(bg="#E3FAE3")
User_answer2.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
Easy_mode.config(bg="#E3FAE3")
back_button.config(bg="#E3FAE3")
Message2.config(bg="#E3FAE3")
Next_Question_3.configure(bg="#E3FAE3")
Equal1.configure(bg="#E3FAE3")
root.configure(bg="#E3FAE3", borderwidth=10)

#---------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------

#= = = = = = = = = = = =  = = = = = = = = = = = = =  = = = = = = = 
#- - - - - - - - - - - Easy Question 3: - - - - - - - - - - - - - -
#= = = = = = = = = = = =  = = = = = = = = = = = = =  = = = = = = = 
#declar clear message
def define():   
    msg_label.config(text="")
    
#Functions
def Exit():
    messagebox.showinfo("Exit", "Closing Window...")

def show_username():
    username

def Submit_easy3():

    num1 = 25
    num2 = 0.5
    result = num1/num2 #Result for Equation 6 / 0.2
     
    answer = User_answer3.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label3.config(text="Invalid input!")
        return
    

     #Check submitted answer
    if num_answer == result:
        msg_label3.config(text="Correct Answer! " + str(result))
    else:
        msg_label3.config(text="Incorrect answer!")

# message Label - show message to user
msg_label3 = tk.Label(frame5, text = "", font = ("Gentium Basic", 13))
msg_label3.place(x=500, y=230)

#1. Back button
back_button = tk.Button(frame5,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame4)
back_button.place(x=20, y=10)

#Message for User
Message2 = tk.Label(frame5,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message2.place(x=200, y=10)

#Username Label
Username = tk.Label(frame5,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=7)
Username.place(x=470, y=80)

#Easy mode label
Easy_mode = tk.Label(frame5,
                       text="Easy mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Easy_mode.place(x=475, y=15)

#Star Image - horizontal
level2_star_img = tk.PhotoImage(file="Level_images/Easy_lvl.png")
easy_image1 = tk.Label(frame5,image=level2_star_img)
easy_image1.place(x=30, y=70)

#Picture of Equation - equation
Question3 = tk.PhotoImage(file="Question_images/Question 3- Easy.png")
equation3 = tk.Label(frame5,image=Question3)
equation3.place(x=165, y=120)


#Equals Sign
Equal2 = tk.Label(frame5, text="=", font=('Gentium Basic', 50))
Equal2.place(x=480, y=177)#Position of Equal sign


#Answer Label
Answer = tk.Label(frame5,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)

#7. Entry - Answer User Input
User_answer3 = tk.Entry(frame5,
                 font=("Gentium Basic", 13),
                 width=10,
                 borderwidth=4,
                )
User_answer3.place(x=540, y=180)

#Next Question Button
Next_Question4 = tk.Button(frame5,
                       text="Next",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=7,
                       command=show_frame6)
Next_Question4.place(x=545, y=250)


#8. Submit button - position: center
submit = tk.Button(frame5,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                   command=Submit_easy3)#add command later
submit.place(x=240, y=350)


#9. Exit button
exit_button = tk.Button(frame5,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

#All Background configurations
msg_label3.config(bg="#E3FAE3")
exit_button.config(bg="#E3FAE3")
User_answer3.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
Easy_mode.config(bg="#E3FAE3")
back_button.config(bg="#E3FAE3")
Message2.config(bg="#E3FAE3")
Equal2.configure(bg="#E3FAE3")

equation3.config(bg="#E3FAE3")
easy_image1.config(bg="#E3FAE3")

root.configure(bg="#E3FAE3", borderwidth=10)

#---------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------

#= = = = = = = = = = = =  = = = = = = = = = = = = =  = = = = = = = 
#- - - - - - - - - - - Easy Question 4: - - - - - - - - - - - - - -
#= = = = = = = = = = = =  = = = = = = = = = = = = =  = = = = = = = 
#declar clear message
def define():   
    msg_label.config(text="")
    
#Functions
def Exit():
    messagebox.showinfo("Exit", "Closing Window...")

def show_username():
    username

def Submit_easy4():

    num1 = 15
    num2 = 0.3
    result = num1/num2 #Result for Equation 6 / 0.2
     
    answer = User_answer4.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label4.config(text="Invalid input!")
        return
    

     #Check submitted answer
    if num_answer == result:
        msg_label4.config(text="Correct Answer! " + str(result))
    else:
        msg_label4.config(text="Incorrect answer!")




# message Label - show message to user
msg_label4 = tk.Label(frame6, text = "", font = ("Gentium Basic", 13))
msg_label4.place(x=500, y=230)

#1. Back button
back_button = tk.Button(frame6,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame5)
back_button.place(x=20, y=10)

#Message for User
Message2 = tk.Label(frame6,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message2.place(x=200, y=10)

#Username Label
Username = tk.Label(frame6,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=7)
Username.place(x=470, y=80)

#Easy mode label
Easy_mode = tk.Label(frame6,
                       text="Easy mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Easy_mode.place(x=475, y=15)

#Star Image - horizontal
level2_star_image = tk.PhotoImage(file="Level_images/Easy_lvl.png")
easy_image2 = tk.Label(frame6,image=level2_star_image)
easy_image2.place(x=30, y=70)

#Picture of Equation - equation
Question4 = tk.PhotoImage(file="Question_images/Question 4- Easy.png")
equation4 = tk.Label(frame6,image=Question4)
equation4.place(x=165, y=120)


#Equals Sign
Equal3 = tk.Label(frame6, text="=", font=('Gentium Basic', 50))
Equal3.place(x=480, y=177)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame6,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)

#7. Entry - Answer User Input
User_answer4 = tk.Entry(frame6,
                 font=("Gentium Basic", 13),
                 width=10,
                 borderwidth=4,
                )
User_answer4.place(x=540, y=180)

#8. Submit button - position: center
submit = tk.Button(frame6,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                       command=Submit_easy4)
submit.place(x=240, y=350)


#9. Exit button
exit_button = tk.Button(frame6,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

msg_label4.config(bg="#E3FAE3")
exit_button.config(bg="#E3FAE3")
User_answer4.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
Easy_mode.config(bg="#E3FAE3")
back_button.config(bg="#E3FAE3")
Message2.config(bg="#E3FAE3")
Equal3.configure(bg="#E3FAE3")

equation4.config(bg="#E3FAE3")
easy_image2.config(bg="#E3FAE3")

#---------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
#       MEDIUM MODE - QUESTION 1:
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
#declar clear message
def define():   
    msg_label.config(text="")
    
#Functions
def Exit():
    messagebox.showinfo("Exit", "Closing Window...")

def show_username():
    username

def Submit():

    num1 = 25
    num2 = 0.5
    result = num1/num2 #Result for Equation 6 / 0.2
     
    answer = User_answer3.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label3.config(text="Invalid input!")
        return
    

     #Check submitted answer
    if num_answer == result:
        msg_label3.config(text="Correct Answer! " + str(result))
    else:
        msg_label3.config(text="Incorrect answer!")


# message Label - show message to user
msg_label = tk.Label(frame7, text = "", font = ("Gentium Basic", 13))
msg_label.place(x=500, y=230)

#1. Back button
back_button = tk.Button(frame7,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13)
back_button.place(x=20, y=10)

#Message for User
Message2 = tk.Label(frame7,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message2.place(x=200, y=10)

#Username Label
Username = tk.Label(frame7,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=7)
Username.place(x=470, y=80)

#Easy mode label
Easy_mode = tk.Label(frame7,
                       text="Easy mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Easy_mode.place(x=475, y=15)

#Star Image - horizontal
Medium_star_image = tk.PhotoImage(file="Level_images/Medium_lvl.png")
medium_image2 = tk.Label(frame7,image=Medium_star_image)
medium_image2.place(x=30, y=70)

#Picture of Equation - equation
Medium_Eq1 = tk.PhotoImage(file="Question_images/Question 1- Medium.png")
med_equation1 = tk.Label(frame7,image=Medium_Eq1)
med_equation1.place(x=190, y=140)#x = horizontal(left-right) | y = vertical (up-down)

#Equals Sign
Equal4 = tk.Label(frame7, text="=", font=('Gentium Basic', 50))
Equal4.place(x=450, y=158)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame7,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)

#7. Entry - Answer User Input
User_answer5 = tk.Entry(frame7,
                 font=("times new roman", 13),
                 width=10,
                 borderwidth=4,
                )
User_answer5.place(x=540, y=180)

#8. Submit button - position: center
submit = tk.Button(frame7,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13)
submit.place(x=240, y=350)


#9. Exit button
exit_button = tk.Button(frame7,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

msg_label.config(bg="#E3FAE3")
exit_button.config(bg="#E3FAE3")
User_answer5.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
Easy_mode.config(bg="#E3FAE3")
back_button.config(bg="#E3FAE3")
Message2.config(bg="#E3FAE3")
Equal4.configure(bg="#E3FAE3")

med_equation1.config(bg="#E3FAE3")
medium_image2.config(bg="#E3FAE3")



frame1.tkraise()

root.resizable(False, False)
root.mainloop()#Keep main window open until user decides to close the window of the program
