# Taele Alisa
#Date: 10/08/26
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

#-----------------------------------------
#   MAIN Window - tk.Frame configurations
#-----------------------------------------
window = tk.Frame(root)
window.pack(fill="both", expand=True)

#--------------------------------------
#   DIFFERENT WINDOWS FOR GUI APP
#--------------------------------------

frame1 = tk.Frame(root, bg="#E3FAE3")   #Login/Signup Page
frame2 = tk.Frame(root, bg="#E3FAE3")   #Different Levels
frame3 = tk.Frame(root, bg="#E3FAE3")   #Easy Mode - Question 1
frame4 = tk.Frame(root, bg="#E3FAE3")   #Easy Question 2
frame5 = tk.Frame(root, bg="#E3FAE3")   #Easy Quation 3
frame6 = tk.Frame(root, bg="#E3FAE3")   #Easy Question 4
frame7 = tk.Frame(root, bg="#E3FAE3")   #Medium Mode - Question 1
frame8 = tk.Frame(root, bg="#E3FAE3")   #Medium Mode - Question 2
frame9 = tk.Frame(root, bg="#E3FAE3")   #Medium Mode - Question 3
frame10 = tk.Frame(root, bg="#E3FAE3")  #Medium Mode - Question 4
frame11 = tk.Frame(root, bg="#E3FAE3")  #Hard Mode - Question 1
frame12 = tk.Frame(root, bg="#E3FAE3")  #Hard Mode - Question 2
frame13 = tk.Frame(root, bg="#E3FAE3")  #Hard Mode - Question 3
frame14 = tk.Frame(root, bg="#E3FAE3")  #Hard Mode - Question 4
frame15 = tk.Frame(root, bg="#E3FAE3") #Final ScoreBoard of Quiz 

#For loop to indicate structured size (height/width) of Main Window for all different levels of GUI app
for frame in (frame1, frame2, frame3,
              frame4, frame5, frame6,
              frame7, frame8, frame9,
              frame10, frame11, frame12,
              frame13, frame14, frame15):
    frame.place(relx=0, rely=0, relwidth=1, relheight=1)


#- - - - - - - - - - - - 
#Frame 1 - Main Window
#- - - - - - - - - - - -
def show_frame1():
    frame1.tkraise()
    
#- - - - - - - - - - - - - - - - - - - - 
#Frame 2 - Welcome Screen = Login/Signup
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

#--------------------------
#Collect Username

def get_username():
    value = username_entry.get()

    label.config(text=value)

def add_user_points():
    points.set(points.get() + 1)

points = tk.IntVar(value=0)

#- - - - - - - - - - - - - -
#Frame 3 - Easy Question 1
#- - - - - - - - - - - - - -
def show_frame3():
    frame3.tkraise()
    

#- - - - - - - - - - - - - -
#Frame 4 - Easy Question 2
#- - - - - - - - - - - - - -
def show_frame4():
    frame4.tkraise()
    
#- - - - - - - - - - - - - -
#Window 5 - Easy Question 3
#- - - - - - - - - - - - - -
def show_frame5():
    frame5.tkraise()

#- - - - - - - - - - - - - -
#Frame 6 - Easy Question 4
#- - - - - - - - - - - - - -
def show_frame6():
    frame6.tkraise()

#- - - - - - - - - - - - - - - - - - -
#Frame 7 - Medium Mode = Question 1
#- - - - - - - - - - - - - - - - - - - 
def show_frame7():
    frame7.tkraise()
    
#- - - - - - - - - - - - - - - - - - - 
#Frame 8 - Medium Mode = Question 2
#- - - - - - - - - - - - - - - - - - -  
def show_frame8():
    frame8.tkraise()

#- - - - - - - - - - - - - - - - - - - 
#Frame 9- Medium Mode = Question 3
#- - - - - - - - - - - - - - - - - - -  
def show_frame9():
    frame9.tkraise()


#- - - - - - - - - - - - - - - - - - - 
#Frame 10 - Medium Mode = Question 4
#- - - - - - - - - - - - - - - - - - -  
def show_frame10():
    frame10.tkraise()

#- - - - - - - - - - - - - - - - - - - 
#Frame 11 - HARD Mode = Question 1
#- - - - - - - - - - - - - - - - - - -  
def show_frame11():
    frame11.tkraise()

#- - - - - - - - - - - - - - - - - - - 
#Frame 12 - HARD Mode = Question 2
#- - - - - - - - - - - - - - - - - - -  
def show_frame12():
    frame12.tkraise()


#- - - - - - - - - - - - - - - - - - - 
#Frame 13 - HARD Mode = Question 3
#- - - - - - - - - - - - - - - - - - -  
def show_frame13():
    frame13.tkraise()

#- - - - - - - - - - - - - - - - - - - 
#Frame 14 - HARD Mode = Question 4
#- - - - - - - - - - - - - - - - - - -  
def show_frame14():
    frame14.tkraise()

#- - - - - - - - - - - - - - - - - - - 
#Frame 15 - SCOREBOARD
#- - - - - - - - - - - - - - - - - - -  
def show_frame15():
    frame15.tkraise()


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

def get_username():
    value = username_entry.get()
    print(value)

    label.config(text=value)

    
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

get_username = tk.StringVar()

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
                 borderwidth=4,#Border Width of Label
                 textvariable=get_username)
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
#           3 Different Levels Window 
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
Hard_Button = tk.Button(frame2,text="HARD", font=('Gentium Basic', 10), width=20, height=5, borderwidth=2, command=show_frame11)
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
def Exit():
    response = messagebox.askyesno(
        "Exit", 
        "Do you want to return to the Level Section?\n\n(Click 'No' to end the program)"
    )
    if response:
        show_frame2()
    else:
        root.destroy()
        
def show_username():
    username


#Submit Function
def Submit_Easy1():     

     #Calculation for Equation 0.784 % 0.7 
     num1 = 0.784
     num2 = 0.7
     result = num1/num2
     result = float(result)#Result = 1.12
     
     answer = User_answer.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
     #Try & Except Check 
     try:
        num_answer = float(answer)
     except ValueError:
        msg_label1.config(text="Invalid input!")#Label - Message display to user for warning!
        return
    


     #Check if submitted answer matches with result
     if num_answer == result:
        msg_label1.config(text="Correct Answer! " + str(result))
        add_user_points() #Store User Points
     else:
        msg_label1.config(text="Incorrect answer!")

     
# message Label - show message to user
msg_label1 = tk.Label(frame3, text = "", font = ("Gentium Basics", 13))
msg_label1.place(x=500, y=240)

#Back button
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

#Username Label
Username = tk.Label(frame3,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=10,
                       textvariable=get_username)
Username.place(x=470, y=80)

#Easy mode label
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

#Equation image
display_img2 = tk.PhotoImage(file="Question_images/Question 1- Easy.png")
equation = tk.Label(frame3,image=display_img2)
equation.place(x=160, y=120)


#Equals Sign
Equal = tk.Label(frame3, text="=", font=('Gentium Basic', 50))
Equal.place(x=475, y=160)#Position of Equal sign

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
msg_label1.config(bg="#E3FAE3")#Message - Label for 
Message.config(bg="#E3FAE3")#Message Display - "Solve this Equation"
exit_button.config(bg="#ffffff")#Exit Button
User_answer.config(bg="#E3FAE3")#User_Entry for answer
Answer.config(bg="#E3FAE3")#Answer Label
submit.config(bg="#ffffff")#Submit button (check answer)
Username.config(bg="#E3FAE3")#Username Displayed
Easy_mode.config(bg="#E3FAE3")#Easy Mode - Display Label
back_button.config(bg="#ffffff")#Back / Return last screen Button
Next_Question.config(bg="#ffffff")#Next Question Button
Equal.config(bg="#E3FAE3")#Equal Sign 

root.configure(bg="#E3FAE3", borderwidth=10)


#---------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------

#= = = = = = = = = = = =  = = = = = = = = = = = = =  = = = = = = = 
#- - - - - - - - - - - EASY MODE - Question 2: - - - - - - - - - - - - - -
#= = = = = = = = = = = =  = = = = = = = = = = = = =  = = = = = = = 
def Exit():
    response = messagebox.askyesno(
        "Exit", 
        "Do you want to return to the Level Section?\n\n(Click 'No' to end the program)"
    )
    if response:
        show_frame2()
    else:
        root.destroy()
        
#Show Username
def show_username():
    username

#Submit - Check user's answer
def Submit_easy2():
    
    num1 = 6
    num2 = 0.2
    result = num1/num2 #Result for Equation 6 / 0.2 = 30
     
    answer = User_answer2.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label2.config(text="Invalid input!")
        return
    

     #Check if submitted answer (provided by user) matches with result
    if num_answer == result:
        msg_label2.config(text="Correct Answer! " + str(result))
        add_user_points() #Store User Points
    else:
        msg_label2.config(text="Incorrect answer!")


# message Label - show message to user after checking their answer provided
msg_label2 = tk.Label(frame4, text = "", font = ("Gentium Basic", 13))
msg_label2.place(x=500, y=240)

#1. Back button
back_button = tk.Button(frame4,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame3)
back_button.place(x=20, y=10)

#Heading for Equation 
Message2 = tk.Label(frame4,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message2.place(x=185, y=10)

#Easy Mode - Display (Label)
Easy_mode = tk.Label(frame4,
                       text="Easy mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Easy_mode.place(x=475, y=15)

#Username Label
Username = tk.Label(frame4,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=10,
                       textvariable=get_username)
Username.place(x=470, y=80)

#Easy Level Start Design 
level2_star = tk.PhotoImage(file="Level_images/Easy_lvl.png")
easy_image = tk.Label(frame4,image=level2_star)
easy_image.place(x=30, y=70)

#Equation
Question2 = tk.PhotoImage(file="Question_images/Question 2- Easy.png")
equation2 = tk.Label(frame4,image=Question2)
equation2.place(x=165, y=120)


#Equals Sign
Equal1 = tk.Label(frame4, text="=", font=('Gentium Basic', 50))
Equal1.place(x=475, y=160)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame4,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)

#Entry - Answer User Input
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


#Submit button - position: center
submit = tk.Button(frame4,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                       command=Submit_easy2)
submit.place(x=240, y=350)


#Exit button
exit_button = tk.Button(frame4,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)


#All Background Color Configrations
msg_label2.config(bg="#E3FAE3")
exit_button.config(bg="#ffffff")
User_answer2.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
Easy_mode.config(bg="#E3FAE3")
back_button.config(bg="#ffffff")
Message2.config(bg="#E3FAE3")
Next_Question_3.configure(bg="#ffffff")
Equal1.configure(bg="#E3FAE3")
root.configure(bg="#E3FAE3", borderwidth=10)

#---------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------

#= = = = = = = = = = = =  = = = = = = = = = = = = =  = = = = = = = 
#- - - - - - - - - - - Easy Question 3: - - - - - - - - - - - - - -
#= = = = = = = = = = = =  = = = = = = = = = = = = =  = = = = = = =
def Exit():
    response = messagebox.askyesno(
        "Exit", 
        "Do you want to return to the Level Section?\n\n(Click 'No' to end the program)"
    )
    if response:
        show_frame2()
    else:
        root.destroy()
        
#display Username - Function
def show_username():
    username

#Submit Function - Check User's entered answer
def Submit_easy3():

    num1 = 25
    num2 = 0.5
    result = num1/num2 #Result for Equation 25/0.5 = 50
     
    answer = User_answer3.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label3.config(text="Invalid input!")
        return
    

     #Check if submitted answer matches with result
    if num_answer == result:
        msg_label3.config(text="Correct Answer! " + str(result))
        add_user_points() #Store User Points
    else:
        msg_label3.config(text="Incorrect answer!")

# message Label - show message to user
msg_label3 = tk.Label(frame5, text = "", font = ("Gentium Basic", 13))
msg_label3.place(x=500, y=240)

#Back button
back_button = tk.Button(frame5,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame4)
back_button.place(x=20, y=10)

#Display Message - Heading for Equation
Message3 = tk.Label(frame5,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message3.place(x=185, y=10)

#Username Label - Display Username
Username = tk.Label(frame5,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=10,
                        textvariable=get_username)
Username.place(x=470, y=80)

#Easy mode label
Easy_mode = tk.Label(frame5,
                       text="Easy mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Easy_mode.place(x=475, y=15)

#Easy Level - Star Image
level2_star_img = tk.PhotoImage(file="Level_images/Easy_lvl.png")
easy_image1 = tk.Label(frame5,image=level2_star_img)
easy_image1.place(x=30, y=70)

#Equation Image
Question3 = tk.PhotoImage(file="Question_images/Question 3- Easy.png")
equation3 = tk.Label(frame5,image=Question3)
equation3.place(x=165, y=120)


#Equals Sign
Equal2 = tk.Label(frame5, text="=", font=('Gentium Basic', 50))
Equal2.place(x=475, y=160)#Position of Equal sign


#Answer Label
Answer = tk.Label(frame5,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)

#Entry - Answer User Input
User_answer3 = tk.Entry(frame5,
                 font=("Gentium Basic", 13),
                 width=10,
                 borderwidth=4,
                )
User_answer3.place(x=540, y=180)

#Next Question Button - Show next Question
Next_Question_4 = tk.Button(frame5,
                       text="Next",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=7,
                       command=show_frame6)
Next_Question_4.place(x=540, y=290)



#Submit button
submit = tk.Button(frame5,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                   command=Submit_easy3)#add command later
submit.place(x=240, y=350)


#Exit button
exit_button = tk.Button(frame5,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

#All Background configurations
msg_label3.config(bg="#E3FAE3")
exit_button.config(bg="#ffffff")
User_answer3.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
Easy_mode.config(bg="#E3FAE3")
back_button.config(bg="#ffffff")
Equal2.configure(bg="#E3FAE3")
Message3.configure(bg="#E3FAE3")
equation3.config(bg="#E3FAE3")
Next_Question_4.config(bg="#ffffff")
easy_image1.config(bg="#E3FAE3")

root.configure(bg="#E3FAE3", borderwidth=10)

#---------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------

#= = = = = = = = = = = =  = = = = = = = = = = = = =  = = = = = = = 
#- - - - - - - - - - - Easy Question 4: - - - - - - - - - - - - - -
#= = = = = = = = = = = =  = = = = = = = = = = = = =  = = = = = = =
def Exit():
    response = messagebox.askyesno(
        "Exit", 
        "Do you want to return to the Level Section?\n\n(Click 'No' to end the program)"
    )
    if response:
        show_frame2()
    else:
        root.destroy()

#Username Function - Display only
def show_username():
    username

#Submit Function - Check User's entered answer
def Submit_easy4():

    num1 = 15
    num2 = 0.3
    result = num1/num2 #Result for Equation 15 % 0.3 = 50
     
    answer = User_answer4.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label4.config(text="Invalid input!")
        return
    

     #Check if submitted answer matches with result
    if num_answer == result:
        msg_label4.config(text="Correct Answer! " + str(result))
        add_user_points() #Store User Points
    else:
        msg_label4.config(text="Incorrect answer!")




# message Label - show message to user after entering their answer
msg_label4 = tk.Label(frame6, text = "", font = ("Gentium Basic", 13))
msg_label4.place(x=500, y=240)

#Back button - return to previous frame
back_button = tk.Button(frame6,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame5)
back_button.place(x=20, y=10)

#Message for User - Display Heading for Equation
Message4 = tk.Label(frame6,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message4.place(x=185, y=10)

#Username Label
Username = tk.Label(frame6,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=10,
                       textvariable=get_username)
Username.place(x=470, y=80)

#Easy mode label
Easy_mode = tk.Label(frame6,
                       text="Easy mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Easy_mode.place(x=475, y=15)

#Easy Level - Star Image
level2_star_image = tk.PhotoImage(file="Level_images/Easy_lvl.png")
easy_image2 = tk.Label(frame6,image=level2_star_image)
easy_image2.place(x=30, y=70)

#Equation
Question4 = tk.PhotoImage(file="Question_images/Question 4- Easy.png")
equation4 = tk.Label(frame6,image=Question4)
equation4.place(x=165, y=120)


#Equals Sign
Equal3 = tk.Label(frame6, text="=", font=('Gentium Basic', 50))
Equal3.place(x=475, y=160)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame6,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)

#Entry - User Input (enter their answer here)
User_answer4 = tk.Entry(frame6,
                 font=("Gentium Basic", 13),
                 width=10,
                 borderwidth=4,
                )
User_answer4.place(x=540, y=180)

#Show Scoreboard
Scoreboard_easy = tk.Button(frame6,
                       text="Show Score",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=12,
                       command=show_frame15)
Scoreboard_easy.place(x=500, y=290)

#Submit button
submit = tk.Button(frame6,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                       command=Submit_easy4)
submit.place(x=240, y=350)


#Exit button
exit_button = tk.Button(frame6,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

#All Background Congigurations
msg_label4.config(bg="#E3FAE3")
exit_button.config(bg="#ffffff")
User_answer4.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
Easy_mode.config(bg="#E3FAE3")
back_button.config(bg="#ffffff")
Message2.config(bg="#E3FAE3")
Equal3.configure(bg="#E3FAE3")
Message4.config(bg="#E3FAE3")
Scoreboard_easy.config(bg="#ffffff")


equation4.config(bg="#E3FAE3")
easy_image2.config(bg="#E3FAE3")

#---------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
#       MEDIUM MODE - QUESTION 1:
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
def Exit():
    response = messagebox.askyesno(
        "Exit", 
        "Do you want to return to the Level Section?\n\n(Click 'No' to end the program)"
    )
    if response:
        show_frame2()
    else:
        root.destroy()

#Username Function - Display only
def show_username():
    username

#Submit Function - Check User's entered answer
def Submit_med1():

    num1 = 142
    num2 = 13
    result = num1*num2 #Result for Equation 2.9 x 5 = 14.5
     
    answer = User_answer5.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label5.config(text="Invalid input!")
        return
    

     #Check if submitted answer matches with result
    if num_answer == result:
        msg_label5.config(text="Correct Answer! " + str(result))
        add_user_points() #Store User Points
    else:
        msg_label5.config(text="Incorrect answer!")


# message Label - show message to user after entering their answer
msg_label5 = tk.Label(frame7, text = "", font = ("Gentium Basic", 13))
msg_label5.place(x=500, y=234)

#Back button - return to previous frame
back_button = tk.Button(frame7,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame2)
back_button.place(x=20, y=10)

#Message for User - Display Heading for Equation
Message2 = tk.Label(frame7,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message2.place(x=180, y=10)

#Username Label
Username = tk.Label(frame7,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=10,
                       textvariable=get_username)
Username.place(x=470, y=80)

#Medium mode label
Medium_mode = tk.Label(frame7,
                       text="Medium mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Medium_mode.place(x=475, y=15)

#Medium Level - Star Image
Medium_star_image = tk.PhotoImage(file="Level_images/Medium_lvl.png")
medium_image2 = tk.Label(frame7,image=Medium_star_image)
medium_image2.place(x=30, y=70)

#Equation
Medium_Eq1 = tk.PhotoImage(file="Question_images/Medium - Question 1.png")
med_equation1 = tk.Label(frame7,image=Medium_Eq1)
med_equation1.place(x=170, y=140)#x = horizontal(left-right) | y = vertical (up-down)

#Equals Sign
Equal4 = tk.Label(frame7, text="=", font=('Gentium Basic', 50))
Equal4.place(x=483, y=158)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame7,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)


#Next Question Button
Next_Question5 = tk.Button(frame7,
                       text="Next",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=7,
                       command=show_frame8)
Next_Question5.place(x=540, y=290)



#Entry - User Input (enter their answer here)
User_answer5 = tk.Entry(frame7,
                 font=("times new roman", 13),
                 width=10,
                 borderwidth=4,
                )
User_answer5.place(x=540, y=180)

#Submit button
submit = tk.Button(frame7,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                       command=Submit_med1)
submit.place(x=240, y=350)


#9. Exit button
exit_button = tk.Button(frame7,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

#All Background Configurations
msg_label5.config(bg="#E3FAE3")
exit_button.config(bg="#ffffff")
User_answer5.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
Medium_mode.config(bg="#E3FAE3")
back_button.config(bg="#ffffff")
Message2.config(bg="#E3FAE3")
Equal4.configure(bg="#E3FAE3")
Next_Question5.config(bg="#ffffff")

med_equation1.config(bg="#E3FAE3")
medium_image2.config(bg="#E3FAE3")

#---------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
#       MEDIUM MODE - QUESTION 2:
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
def Exit():
    response = messagebox.askyesno(
        "Exit", 
        "Do you want to return to the Level Section?\n\n(Click 'No' to end the program)"
    )
    if response:
        show_frame2()
    else:
        root.destroy()

#Username Function - Display only
def show_username():
    username

#Submit Function - Check User's entered answer
def Submit_med2():

    num1 = 193
    num2 = 25
    result = num1*num2 #Result for Equation 3.8 x 9 = 34.2
     
    answer = User_answer6.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label6.config(text="Invalid input!")
        return
    

     #Check if submitted answer matches with result
    if num_answer == result:
        msg_label6.config(text="Correct Answer! " + str(result))
        add_user_points() #Store User Points
    else:
        msg_label6.config(text="Incorrect answer!")

# message Label - show message to user after entering their answer
msg_label6 = tk.Label(frame8, text = "", font = ("Gentium Basic", 13))
msg_label6.place(x=500, y=234)

#Back button - return to previous frame
back_button = tk.Button(frame8,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                        command=show_frame7)
back_button.place(x=20, y=10)

#Message for User - Display Heading for Equation
Message2 = tk.Label(frame8,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message2.place(x=180, y=10)

#Username Label
Username = tk.Label(frame8,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=10,
                       textvariable=get_username)
Username.place(x=470, y=80)

#Medium mode label
Medium_mode = tk.Label(frame8,
                       text="Medium mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Medium_mode.place(x=475, y=15)

#Medium Level - Star Image
Medium_star_image2 = tk.PhotoImage(file="Level_images/Medium_lvl.png")
medium_image3 = tk.Label(frame8,image=Medium_star_image2)
medium_image3.place(x=30, y=70)

#Equation
Medium_Eq2 = tk.PhotoImage(file="Question_images/Medium - Question 2.png")
med_equation2 = tk.Label(frame8,image=Medium_Eq2)
med_equation2.place(x=170, y=140)#x = horizontal(left-right) | y = vertical (up-down)

#Equals Sign
Equal4 = tk.Label(frame8, text="=", font=('Gentium Basic', 50))
Equal4.place(x=483, y=158)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame8,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)

#Next Question Button
Next_Question_medi3 = tk.Button(frame8,
                       text="Next",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=7,
                       command=show_frame9,
                         relief="flat")
Next_Question_medi3.place(x=540, y=290)


#Entry - User Input (enter their answer here)
User_answer6 = tk.Entry(frame8,
                 font=("Gentium Basic", 13),
                 width=10,
                 borderwidth=4,
                )
User_answer6.place(x=540, y=180)

#Submit button
submit = tk.Button(frame8,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                       command=Submit_med2)
submit.place(x=240, y=350)


#9. Exit button
exit_button = tk.Button(frame8,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

#All Background Configurations
msg_label6.config(bg="#E3FAE3")
exit_button.config(bg="#ffffff")
User_answer6.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
Medium_mode.config(bg="#E3FAE3")
back_button.config(bg="#ffffff")
Message2.config(bg="#E3FAE3")
Equal4.configure(bg="#E3FAE3")
Next_Question_medi3.config(bg="#ffffff")

med_equation2.config(bg="#E3FAE3")
medium_image3.config(bg="#E3FAE3")


#---------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
#       MEDIUM MODE - QUESTION 3:
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
def Exit():
    response = messagebox.askyesno(
        "Exit", 
        "Do you want to return to the Level Section?\n\n(Click 'No' to end the program)"
    )
    if response:
        show_frame2()
    else:
        root.destroy()

#Username Function - Display only
def show_username():
    username

#Submit Function - Check User's entered answer
def Submit_med3():

    num1 = 108
    num2 = 17
    result = num1*num2 #Result for Equation 12.8 x 3 = 38.4
     
    answer = User_answer7.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label_med3.config(text="Invalid input!")
        return
    

     #Check if submitted answer matches with result
    if num_answer == result:
        msg_label_med3.config(text="Correct Answer! " + str(result))
        add_user_points() #Store User Points
    else:
        msg_label_med3.config(text="Incorrect answer!")


# message Label - show message to user after entering their answer
msg_label_med3 = tk.Label(frame9, text = "", font = ("Gentium Basic", 13))
msg_label_med3.place(x=500, y=234)

#Back button - return to previous frame
back_button = tk.Button(frame9,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame8)
back_button.place(x=20, y=10)

#Message for User - Display Heading for Equation
Message2 = tk.Label(frame9,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message2.place(x=180, y=10)

#Username Label
Username = tk.Label(frame9,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=10,
                       textvariable=get_username)
Username.place(x=470, y=80)

#Medium mode label
Medium_mode = tk.Label(frame9,
                       text="Medium mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Medium_mode.place(x=475, y=15)

#Medium Level - Star Image
Medium_star_image3 = tk.PhotoImage(file="Level_images/Medium_lvl.png")
medium_image4 = tk.Label(frame9,image=Medium_star_image3)
medium_image4.place(x=30, y=70)

#Equation
Medium_Eq3 = tk.PhotoImage(file="Question_images/Medium - Question 3.png")
med_equation3 = tk.Label(frame9,image=Medium_Eq3)
med_equation3.place(x=170, y=140)#x = horizontal(left-right) | y = vertical (up-down)

#Equals Sign
Equal4 = tk.Label(frame9, text="=", font=('Gentium Basic', 50))
Equal4.place(x=483, y=158)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame9,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)

#Next Question Button
Next_Question_medium4 = tk.Button(frame9,
                       text="Next",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=7,
                       command=show_frame10)
Next_Question_medium4.place(x=540, y=290)

#Entry - User Input (enter their answer here)
User_answer7 = tk.Entry(frame9,
                 font=("times new roman", 13),
                 width=10,
                 borderwidth=4,
                )
User_answer7.place(x=540, y=180)

#Submit button
submit = tk.Button(frame9,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                       command=Submit_med3)
submit.place(x=240, y=350)


#9. Exit button
exit_button = tk.Button(frame9,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

#All Background Configurations
msg_label_med3.config(bg="#E3FAE3")
exit_button.config(bg="#ffffff")
User_answer7.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
Medium_mode.config(bg="#E3FAE3")
back_button.config(bg="#ffffff")
Message2.config(bg="#E3FAE3")
Equal4.configure(bg="#E3FAE3")
Next_Question_medium4.config(bg="#ffffff")

med_equation3.config(bg="#E3FAE3")
medium_image4.config(bg="#E3FAE3")

#---------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
#       MEDIUM MODE - QUESTION 4:
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
def Exit():
    response = messagebox.askyesno(
        "Exit", 
        "Do you want to return to the Level Section?\n\n(Click 'No' to end the program)"
    )
    if response:
        show_frame2()
    else:
        root.destroy()

#Username Function - Display only
def show_username():
    username

#Submit Function - Check User's entered answer
def Submit_med4():
    num1 = 96
    num2 = 92
    result = num1*num2 #Result for Equation 79.5 x 8 = 636
     
    answer = User_answer8.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label_med4.config(text="Invalid input!")
        return
    

    #Check if submitted answer matches with result
    if num_answer == result:
        msg_label_med4.config(text="Correct Answer! " + str(result))
        add_user_points() #Store User Points
    else:
        msg_label_med4.config(text="Incorrect answer!")


#Check if submitted answer matches with result
msg_label_med4 = tk.Label(frame10, text = "", font = ("Gentium Basic", 13))
msg_label_med4.place(x=500, y=234)

#Back button - return to previous frame
back_button = tk.Button(frame10,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame9)
back_button.place(x=20, y=10)

#Message for User - Display Heading for Equation
Message2 = tk.Label(frame10,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message2.place(x=180, y=10)

#Username Label
Username = tk.Label(frame10,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=10,
                       textvariable=get_username)
Username.place(x=470, y=80)

#Medium mode label
Medium_mode = tk.Label(frame10,
                       text="Medium mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Medium_mode.place(x=475, y=15)

#Medium Level - Star Image
Medium_star_image4 = tk.PhotoImage(file="Level_images/Medium_lvl.png")
medium_image5 = tk.Label(frame10,image=Medium_star_image4)
medium_image5.place(x=30, y=70)

#Equation
Medium_Eq4 = tk.PhotoImage(file="Question_images/Medium - Question 4.png")
med_equation4 = tk.Label(frame10,image=Medium_Eq4)
med_equation4.place(x=170, y=140)#x = horizontal(left-right) | y = vertical (up-down)

#Equals Sign
Equal4 = tk.Label(frame10, text="=", font=('Gentium Basic', 50))
Equal4.place(x=483, y=158)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame10,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)


#Entry - User Input (enter their answer here)
User_answer8 = tk.Entry(frame10,
                 font=("times new roman", 13),
                 width=10,
                 borderwidth=4,
                )
User_answer8.place(x=540, y=180)

#Submit button
submit = tk.Button(frame10,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                       command=Submit_med4)
submit.place(x=240, y=350)

#Show Scoreboard
Scoreboard_Med = tk.Button(frame10,
                       text="Show Score",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=12,
                       command=show_frame15)
Scoreboard_Med.place(x=500, y=290)

#Exit button
exit_button = tk.Button(frame10,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

#All Background Configurations
msg_label_med4.config(bg="#E3FAE3")
exit_button.config(bg="#ffffff")
User_answer8.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
Medium_mode.config(bg="#E3FAE3")
back_button.config(bg="#ffffff")
Message2.config(bg="#E3FAE3")
Equal4.configure(bg="#E3FAE3")
Next_Question5.config(bg="#E3FAE3")
Scoreboard_Med.config(bg="#ffffff")

med_equation4.config(bg="#E3FAE3")
medium_image5.config(bg="#E3FAE3")

#---------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
#       HARD MODE - QUESTION 1:
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
def Exit():
    response = messagebox.askyesno(
        "Exit", 
        "Do you want to return to the Level Section?\n\n(Click 'No' to end the program)"
    )
    if response:
        show_frame2()
    else:
        root.destroy()

#Username Function - Display only
def show_username():
    username

#Submit Function - Check User's entered answer
def Submit_hard1():

    #Area = 1/2 * base * height
    base = 7
    height = 4
    area = 1/2 * base * height
    result = area #Result = 14
    
    answer = User_answer_hard1.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label_hard1.config(text="Invalid input!")
        return
    
    #Check if submitted answer matches with result
    if num_answer == result:
        msg_label_hard1.config(text="Correct Answer! " + str(result))
        add_user_points() #Store User Points
    else:
        msg_label_hard1.config(text="Incorrect answer!")


# message Label - show message to user after entering their answer
msg_label_hard1 = tk.Label(frame11, text = "", font = ("Gentium Basic", 13))
msg_label_hard1.place(x=500, y=234)

#Back button - return to previous frame
back_button = tk.Button(frame11,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame2)
back_button.place(x=20, y=10)

#Message for User - Display Heading for Equation
Message2 = tk.Label(frame11,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message2.place(x=180, y=10)

#Username Label
Username = tk.Label(frame11,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=10,
                       textvariable=get_username)
Username.place(x=470, y=80)

#Hard mode label
Hard_Mode = tk.Label(frame11,
                       text="Hard mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Hard_Mode.place(x=475, y=15)

#Hard Level - Star Image
hard_star_image1 = tk.PhotoImage(file="Level_images/Hard_lvl.png")#CHANGE HERE NAMES
hard_image1 = tk.Label(frame11,image=hard_star_image1)
hard_image1.place(x=30, y=70)

#Equation
Hard_Eq3 = tk.PhotoImage(file="Question_images/Hard - Question1.png")
hard_equation5 = tk.Label(frame11,image=Hard_Eq3)#CHANGE HERE NAMES
hard_equation5.place(x=170, y=120)#x = horizontal(left-right) | y = vertical (up-down)

#Equals Sign
Equal4 = tk.Label(frame11, text="=", font=('Gentium Basic', 50))
Equal4.place(x=465, y=158)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame11,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)

#Next Question Button - Hard Question 2
Next_Question_hard1 = tk.Button(frame11,
                       text="Next",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=7,
                       command=show_frame12)
Next_Question_hard1.place(x=540, y=290)

#Entry - User Input (enter their answer here)
User_answer_hard1 = tk.Entry(frame11,
                 font=("times new roman", 13),
                 width=10,
                 borderwidth=4,
                )
User_answer_hard1.place(x=540, y=180)

#Submit button
submit = tk.Button(frame11,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                       command=Submit_hard1)
submit.place(x=240, y=350)


#9. Exit button
exit_button = tk.Button(frame11,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

#All Background Configurations
msg_label_hard1.config(bg="#E3FAE3")
exit_button.config(bg="#ffffff")
User_answer_hard1.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
Hard_Mode.config(bg="#E3FAE3")
back_button.config(bg="#ffffff")
Message2.config(bg="#E3FAE3")
Equal4.configure(bg="#E3FAE3")
Next_Question_hard1.config(bg="#ffffff")

hard_equation5.config(bg="#E3FAE3")
hard_image1.config(bg="#E3FAE3")


#---------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
#       HARD MODE - QUESTION 2:
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
def Exit():
    response = messagebox.askyesno(
        "Exit", 
        "Do you want to return to the Level Section?\n\n(Click 'No' to end the program)"
    )
    if response:
        show_frame2()
    else:
        root.destroy()

#Username Function - Display only
def show_username():
    username

#Submit Function - Check User's entered answer
def Submit_hard2():

    #Area = 1/2 * base * height
    base = 5
    height = 12
    area = 1/2 * base * height
    result = area # Result = 30
    
    answer = User_answer_hard2.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label_hard2.config(text="Invalid input!")
        return
    

    #Check if submitted answer matches with result
    if num_answer == result:
        msg_label_hard2.config(text="Correct Answer! " + str(result))
        add_user_points() #Store User Points
    else:
        msg_label_hard2.config(text="Incorrect answer!")


# message Label - show message to user after entering their answer
msg_label_hard2 = tk.Label(frame12, text = "", font = ("Gentium Basic", 13))
msg_label_hard2.place(x=500, y=234)

#Back button - return to previous frame
back_button = tk.Button(frame12,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame11)
back_button.place(x=20, y=10)

#Message for User - Display Heading for Equation
Message2 = tk.Label(frame12,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message2.place(x=190, y=10)

#Username Label
Username = tk.Label(frame12,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=10,
                       textvariable=get_username)
Username.place(x=470, y=80)


#Hard mode label
Hard_mode = tk.Label(frame12,
                       text="Hard mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Hard_mode.place(x=475, y=15)

#Hard Level - Star Image
hard_star_image2 = tk.PhotoImage(file="Level_images/Hard_lvl.png")#CHANGE HERE NAMES
hard_image2 = tk.Label(frame12,image=hard_star_image2)
hard_image2.place(x=30, y=70)

#Equation
hard_Eq2 = tk.PhotoImage(file="Question_images/Hard - Question 2.png")
hard_equation2 = tk.Label(frame12, image=hard_Eq2)
hard_equation2.place(x=160, y=120)#x = horizontal(left-right) | y = vertical (up-down)

#Equals Sign
Equal4 = tk.Label(frame12, text="=", font=('Gentium Basic', 50))
Equal4.place(x=465, y=158)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame12,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)


#Entry - User Input (enter their answer here)
User_answer_hard2 = tk.Entry(frame12,
                 font=("times new roman", 13),
                 width=10,
                 borderwidth=4,
                )
User_answer_hard2.place(x=540, y=180)

#Next Question Button - Hard Question 2
Next_Question_hard3 = tk.Button(frame12,
                       text="Next",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=7,
                       command=show_frame13)
Next_Question_hard3.place(x=540, y=290)


#Submit button - Check Answer
submit = tk.Button(frame12,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                       command=Submit_hard2)
submit.place(x=240, y=350)


#9. Exit button
exit_button = tk.Button(frame12,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

#All Background Configurations
msg_label_hard2.config(bg="#E3FAE3")
exit_button.config(bg="#ffffff")
User_answer_hard2.config(bg="#E3FAE3")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
Username.config(bg="#E3FAE3")
Hard_mode.config(bg="#E3FAE3")
back_button.config(bg="#ffffff")
Message2.config(bg="#E3FAE3")
Equal4.configure(bg="#E3FAE3")
Next_Question_hard3.config(bg="#ffffff")

hard_equation2.config(bg="#E3FAE3")
hard_image2.config(bg="#E3FAE3")


#---------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
#       HARD MODE - QUESTION 3:
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
def Exit():
    response = messagebox.askyesno(
        "Exit", 
        "Do you want to return to the Level Section?\n\n(Click 'No' to end the program)"
    )
    if response:
        show_frame2()
    else:
        root.destroy()

#Submit Button - Check User's answer
def Submit_hard3():

    #Area = 1/2 * base * height
    base = 9
    height = 6
    area = 1/2 * base * height
    result = area #Result = 27
    
    answer = User_answer_hard3.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label_hard3.config(text="Invalid input!")
        return
    

    #Check if submitted answer matches with result
    if num_answer == result:
        msg_label_hard3.config(text="Correct Answer! " + str(result))
        add_user_points() #Store User Points
    else:
        msg_label_hard3.config(text="Incorrect answer!")


# message Label - show message to user after entering their answer
msg_label_hard3 = tk.Label(frame13, text = "", font = ("Gentium Basic", 13))
msg_label_hard3.place(x=500, y=234)

#Back button - return to previous frame
back_button = tk.Button(frame13,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame12)
back_button.place(x=20, y=10)

#Message for User - Display Heading for Equation
Message2 = tk.Label(frame13,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message2.place(x=190, y=10)

#Username Label
Username = tk.Label(frame13,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=10,
                       textvariable=get_username)
Username.place(x=470, y=80)


#Hard mode label
Hard_mode = tk.Label(frame13,
                       text="Hard mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Hard_mode.place(x=475, y=15)

#Hard Level - Star Image
hard_star_image3 = tk.PhotoImage(file="Level_images/Hard_lvl.png")
hard_image3 = tk.Label(frame13,image=hard_star_image3)
hard_image3.place(x=30, y=70)

#Equation
hard_Eq3 = tk.PhotoImage(file="Question_images/Hard - Question 3.png")
hard_equation3 = tk.Label(frame13,image=hard_Eq3)
hard_equation3.place(x=160, y=120)#x = horizontal(left-right) | y = vertical (up-down)

#Equals Sign
Equal4 = tk.Label(frame13, text="=", font=('Gentium Basic', 50))
Equal4.place(x=477, y=160)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame13,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)


#Entry - User Input (enter their answer here)
User_answer_hard3 = tk.Entry(frame13,
                 font=("times new roman", 13),
                 width=10,
                 borderwidth=4)
User_answer_hard3.place(x=540, y=180)

#Next Question Button - Hard Question 4
Next_Question_hard4 = tk.Button(frame13,
                       text="Next",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=7,
                       command=show_frame14)
Next_Question_hard4.place(x=540, y=290)


#Submit button
submit = tk.Button(frame13,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                       command=Submit_hard3)
submit.place(x=240, y=350)


#9. Exit button
exit_button = tk.Button(frame13,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

#Background Colors for all Buttons / Labels / Entry Box's
msg_label_hard3.config(bg="#E3FAE3")#Display Checked Answer Message
exit_button.config(bg="#ffffff")#Exit Button
Answer.config(bg="#E3FAE3")#Answer Display
submit.config(bg="#ffffff")#Submit Button
User_answer_hard3.config(bg="#E3FAE3")#User Answer - Entry Boc
Username.config(bg="#E3FAE3")#Username Display only
Hard_mode.config(bg="#E3FAE3")#Hard Mode Display - Label
back_button.config(bg="#ffffff")#Back Button
Message2.config(bg="#E3FAE3")
Equal4.configure(bg="#E3FAE3")
Next_Question_hard4.config(bg="#ffffff")


hard_equation3.config(bg="#E3FAE3")
hard_image3.config(bg="#E3FAE3")


#---------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
#       HARD MODE - QUESTION 4:
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =




#Submit Function - Check User's entered answer
def Submit_hard4():

    #Area = 1/2 * base * height
    base = 20
    height = 4
    area = 1/2 * base * height
    result = area #Result = 40
    
    answer = User_answer_hard4.get().strip() #get text and remove
      
    #conversion to integer if not an integer data type
    try:
        num_answer = int(answer)
    except ValueError:
        msg_label_hard4.config(text="Invalid input!")
        return
    

    #Check if submitted answer matches with result
    if num_answer == result:
        msg_label_hard4.config(text="Correct Answer! " + str(result))
        add_user_points() #Store User Points
    else:
        msg_label_hard4.config(text="Incorrect answer!")


# message Label - show message to user after entering their answer
msg_label_hard4 = tk.Label(frame14, text = "", font = ("Gentium Basic", 13))
msg_label_hard4.place(x=500, y=234)

#Back button - return to previous frame
back_button = tk.Button(frame14,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame11)
back_button.place(x=20, y=10)

#Message for User - Display Heading for Equation
Message2 = tk.Label(frame14,
                text="Solve this Equation",
                font=("Gentium Basic", 20),
                borderwidth=4,
                width=20)
Message2.place(x=190, y=10)

#Username Label
Username = tk.Label(frame14,
                       text="Username",
                       font=("Gentium Basic",20),
                       borderwidth=0,
                       width=10,
                       textvariable=get_username)
Username.place(x=470, y=80)


#Hard mode label
Hard_mode = tk.Label(frame14,
                       text="Hard mode",
                       font=("Gentium Basic",20),
                       borderwidth=4,
                       width=13)
Hard_mode.place(x=475, y=15)

#Hard Level - Star Image
hard_star_image4 = tk.PhotoImage(file="Level_images/Hard_lvl.png")
hard_image4 = tk.Label(frame14,image=hard_star_image4)
hard_image4.place(x=30, y=70)

#Equation
hard_Eq4 = tk.PhotoImage(file="Question_images/Hard - Question 4.png")
hard_equation4 = tk.Label(frame14,image=hard_Eq4)
hard_equation4.place(x=160, y=120)#x = horizontal(left-right) | y = vertical (up-down)

#Equals Sign
Equal4 = tk.Label(frame14, text="=", font=('Gentium Basic', 50))
Equal4.place(x=465, y=158)#Position of Equal sign

#Answer Label
Answer = tk.Label(frame14,
                    text="Answer",
                    font=("Gentium Basic",15),
                    borderwidth=4,
                    width=13)
Answer.place(x=514, y=150)


#Entry - User Input (enter their answer here)
User_answer_hard4 = tk.Entry(frame14,
                 font=("times new roman", 13),
                 width=10,
                 borderwidth=4)
User_answer_hard4.place(x=540, y=180)

#Show Scoreboard
Scoreboard1 = tk.Button(frame14,
                       text="Show Score",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=12,
                       command=show_frame15)
Scoreboard1.place(x=500, y=290)


#Submit button
submit = tk.Button(frame14,
                       text="Submit",
                       font=("Gentium Basic",15),
                       borderwidth=4,
                       width=13,
                       command=Submit_hard4)
submit.place(x=240, y=350)

#Exit button
exit_button = tk.Button(frame3,
                        text="Exit",
                        font=("Gentium Basic", 13),
                        borderwidth=5,
                        width=10,
                        command=Exit)
exit_button.place(x=530, y=380)

#Background Colors for all Buttons / Labels / Entry Box's
msg_label_hard4.config(bg="#E3FAE3")
exit_button.config(bg="#ffffff")
Answer.config(bg="#E3FAE3")
submit.config(bg="#ffffff")
User_answer_hard4.config(bg="#E3FAE3")
Username.config(bg="#E3FAE3")
Hard_mode.config(bg="#E3FAE3")
back_button.config(bg="#ffffff")
Message2.config(bg="#E3FAE3")
Equal4.configure(bg="#E3FAE3")
Scoreboard1.configure(bg="#ffffff")

hard_equation4.config(bg="#E3FAE3")
hard_image4.config(bg="#E3FAE3")

#---------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
#       SCOREBOARD - Username & Points Scoreboard = EASY
#= = = = = = = = = = = = = = = = = = = = = = = = = = = = = =

#--------------------------------------
#   Label - Heading Welcome Screen
#--------------------------------------

Heading = tk.Label(frame15, #Main Window Initialized
                   text="ScoreBoard",#Text: to be displayed inside Label
                   font=('Gentium Basic bold', 30))#Text: Font and Size
Heading.place(x=220, y=20)#Label Position
            #x=horizontal position | y = veritcal position

#Label - Username Heading
Username_heading = tk.Label(frame15,
                            text="Username: ",
                            font=('Gentium Basic bold', 16),
                            relief="solid",
                            borderwidth=2)
Username_heading.place(x=100, y=130)

#Label - Display Username
show_username = tk.Label(frame15,
                         textvariable=get_username,
                         font=('Gentium Basic bold', 16),
                         relief="solid",
                         borderwidth=2)
show_username.place(x=100,y=170)

#Label - User's Points
User_points = tk.Label(frame15,
                            text="User Points: ",
                            font=('Gentium Basic bold', 16),
                            relief="solid",
                           borderwidth=2)
User_points.place(x=280, y=130)

#Label - User's points earned
show_points = tk.Label(frame15,
                       textvariable=points,
                       font=('Gentium Basic bold', 16),
                       relief="solid",
                       borderwidth=2)
show_points.place(x=280,y=170)

#Back button - return to previous frame
back_button = tk.Button(frame15,
                       text="Back",
                       font=("Gentium Basic",10),
                       borderwidth=4,
                       width=13,
                       command=show_frame9)
back_button.place(x=20, y=10)


logo_img1 = tk.PhotoImage(file="final_logo.png")
logo_final = tk.Label(frame15,image=logo_img1, width=80, height=80)
logo_final.place(x=600, y=360)

#Background Configurations
logo_final.configure(bg="#E3FAE3")#Heading Label - Background Color

Heading.config(bg="#E3FAE3")
show_username.config(bg="#E3FAE3")
show_points.config(bg="#E3FAE3")
Username_heading.config(bg="#E3FAE3")
User_points.config(bg="#E3FAE3")
back_button.config(bg="#ffffff")

frame1.tkraise()

root.resizable(False, False)
root.mainloop()#Keep main window open until user decides to close the window of the program
