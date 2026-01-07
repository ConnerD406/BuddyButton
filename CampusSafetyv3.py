#  Campus Safety Program  #
#-------------------------------#
#Ver: Prototype                      #
# By: Conner                           #
#     Donovan                          #
#     Cade                                 #
#######################

import sys
import tkinter as tk
from tkinter import messagebox


def welcomeMessage():

    global gender
    global age
    gender=None
    age=None
    
    print("           -----------------------------------------")
    print("           |       CSU Campus Safety Utility       |")
    print("           |               (prototype)                         |")
    print("           |                                                            |")
    print("           |         By: Conner Daniel                    |")
    print("           |               Donovan Neagel                |")
    print("           |               Cade Steele                         |")
    print("           -----------------------------------------")
    print("")
    print("Our program presents a panic button and buddy button")
    print("meant to ensure the safety of CSU students on campus.")
    print("")
    print("")

        
def userChoices():
    global username
    userloggedin=False
    validchoice=False
    
    login={"Big_Papa": "Roll123", "Bassonaholic" : "Moosie", "Cadeboy":"BoyToy125","ez":"ez"}
    
    while userloggedin==False:
        username=input("Username:")
        password=input("Password:")
        if username in login:
            if login[username]==password:
                print("Success, logging you in...")
                try:
                    userlog = open('userLog.txt','w') #userlogged file to keep track of who is logged in.
                    userlog.write(username)
                    userlog.close()
                except:
                    print('Error, file "userLog.txt" not found.')
                userloggedin=True
            else:
                print("Username and password do not match, try again.")
        else:
            print("User doesn't exist, try again.")

    


    if userloggedin==True:

        print("1. Buddy Button")
        print("2. Panic Button")
        print("3. Quit")

    else:
                    print("login plz")
                    
    while (validchoice!=True):
                choice= input("Please enter the number of the desired choice:")

                if (choice=="1"):
                    validchoice==True
                    buddy_buttonv2()
                    break
                        
                if (choice=="2"):
                    validchoice==True
                    panic_button()
                    break

                    
                if (choice=="3"):
                    print("Terminating...")
                    validchoice=True

                    
                if ((choice!="1") and (choice!="2") and (choice!="3")):
                    print("Invalid input, try again")
                    validchoice==False
        
                
        


def buddy_button():
    validchoice=False
    while (validchoice!=True):
        print("Buddy button activated!")
        print("Welcome",username)
        print("1.Drop down menu for preferred gender")
        print("2.Drop down menu for preferred age")
        print("3.Default filters")
        print("4.Return to the main menu")
        print()
        print("--------------------------------------")
        print()
        print("Current gender filter:",gender)
        print("Current age filter:",age)
              
        choice=input("Please enter the number of the desired choice:")

        if choice == '1':
            buddybuttongender()
            
        



        if choice == '3':
            age=None
            gender=None
    
def buddybuttongender():
    validchoice=False
    while (validchoice!=True):
        print("1.Male")
        print("2.Female")
        print("3.Other")
        print("4.None")
        choice=input("Please enter the number of the desired choice:")
        if choice=='1':
            gender="Male"
            print("Gender filter:Male")
            validchoice=True
        if choice=='2':
            gender="Female"
            print("Gender filter:Female")
            validchoice=True
        if choice=='3':
            gender="Other"
            print("Gender filter:Other")
            validchoice=True
        if choice=='4':
            gender=None
            print("Gender filter:None")
            validchoice=True

def buddy_buttonv2(): #New Buddy Button Code
    try:
        logFile = open('userLog.txt','r')
        User = logFile.readline()
        User.split()
        logFile.close()
        print(User)
    except:
        print('User not logged')
    gender = "0"
    age = "0"
    gender = input("What is your gender preference in buddy, or type '0' for no preference.")
    age = str(input("What is your age preference, or type '0' for no preference."))
    gender = gender.lower()
    import sys
    try:
        AFile = open('UserInfo.txt','r')
        RequestFile = open('BuddyRequst.txt','w')
        line = AFile.readline()
        print("Name" + '\t' + "Gender" + '\t' + "Age" + '\t' + "Bio")
        while line:
            splitLine = line.split()
            if (gender == "0"):
                if (age == "0"):
                    print(splitLine[0] + '\t' + splitLine[2] + '\t' + splitLine[3] + '\t' + splitLine[4])
                elif (age == str(splitLine[3])):
                    print(splitLine[0] + '\t' + splitLine[2] + '\t' + splitLine[3] + '\t' + splitLine[4])
            elif (str(splitLine[2]) == gender):
                if (str(splitLine[3]) == age):
                    print(splitLine[0] + '\t' + splitLine[2] + '\t' + splitLine[3] + '\t' + splitLine[4])
                elif( age == "0"):
                    print(splitLine[0] + '\t' + splitLine[2] + '\t' + splitLine[3] + '\t' + splitLine[4])
            line = AFile.readline()
        AFile.close()
        RequestFile = open('BuddyRequst.txt','w')
        AFile = open('UserInfo.txt','r')
        quitvalue = 0
        if quitvalue != "Q":
            print("Or type 'Q' to restart the program.")
            RequestNum = (input("What is the name of person would you like to buddy with?"))
            RequestNum = RequestNum.lower()
            if quitvalue != "Q":
                line = AFile.readline()
                while line:
                    splitLine = line.split()
                    name = splitLine[0]
                    name = name.lower()
                    if name == RequestNum:
                        storedName = name #Prevents an error further down, because name continues to be changed while the while loop happens.
                        RequestFile.write("Buddy Requested by " + User + " to " + name)
                    else:
                        pass
                    line = AFile.readline()
                
                            

        AFile.close()
        RequestFile.close()
        print("Request has been sent to ", storedName)
    except:
        print("File not found.")

def panic_button():

    class MyGui:

        def __init__(self):

            self.root = tk.Tk()
            self.root.lift()
            self.root.attributes("-topmost",True)
            self.label = tk.Label(self.root, text="Panic Button", font=('Arial', 18))
            self.label.pack(padx=10, pady=10)

            self.label2 = tk.Label(self.root, text="Enter reason for Panic here.",font=('Arial',18))
            self.label2.pack(padx=10,pady=10)

            self.textbox = tk.Text(self.root, height=5, font=('Arial', 16))
            self.textbox.pack(padx=10, pady=10)

            self.check_state = tk.IntVar()

            self.check = tk.Checkbutton(self.root, text="Confirm Panic", font=('Arial', 16), variable=self.check_state)
            self.check.pack(padx=10, pady=10)

            self.button = tk.Button(self.root, text="Send Panic", font=('Arial', 18), command=self.show_message)
            self.button.pack(padx=10, pady=10)

            self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

            self.root.mainloop()

        def show_message(self):
            if self.check_state.get() == 0:
                print(self.textbox.get('1.0', tk.END))
            else:
                messagebox.showinfo(title="Alert sent", message="Alert has been sent, call 706-507-8911")
                alert_message= self.textbox.get("1.0",tk.END)

                try:
                    outfile= open("alerts.txt", "w")
                    outfile.write(alert_message)
                    outfile.close()
                except:
                    print("Error: Print file not found.")

        def on_closing(self):
            if messagebox.askyesno(title="Quit?", message="Are you sure?"):
                self.root.destroy()

    MyGui()


        
    
    

def alert():
    
    print("POLICE HELP FUCK OH FUCK")


def main():
    welcomeMessage()
    userChoices()


main()
