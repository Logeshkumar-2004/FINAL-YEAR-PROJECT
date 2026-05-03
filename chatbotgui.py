#Python 3.7 32bit
#Install tkinter
from tkinter import *
import tkinter as tk
import time
import random
import os
os.system('color')
from termcolor import colored
from gtts import gTTS
from playsound import playsound

print (colored('hello', 'red'), colored('world', 'green'))
clrs=['red','green','yellow']
nam=''
# GUI
root = Tk()
    
root.title("Chatbot")

BG_GRAY = "#ABB2B9"
BG_COLOR = "#17202A"
TEXT_COLOR = "#EAECEE"

FONT = "Helvetica 14"
FONT_BOLD = "Helvetica 13 bold"


f=open("welcome.txt","r")
welcomesentences=[]
for t in f:
     welcomesentences.append(t.strip('\n'))

f=open("fees.txt","r")
feessentences=[]
for t in f:
     feessentences.append(t.strip('\n'))

f=open("placement.txt","r")
placementsentences=[]
for t in f:
     placementsentences.append(t.strip('\n'))

f=open("department.txt","r")
departmentsentences=[]
for t in f:
     departmentsentences.append(t.strip('\n'))

f=open("hostel.txt","r")
hostelsentences=[]
for t in f:
     hostelsentences.append(t.strip('\n'))

f=open("course.txt","r")
coursesentences=[]
for t in f:
     coursesentences.append(t.strip('\n'))

def respond(message):
 #print(message+ "in response?")
 if message in responses: 
    bot_message = random.choice(responses[message])
    #print(bot_message)
 else: 
    bot_message = random.choice(responses["default"])
 #language = 'en'
 # Passing the text and language to the engine,          # here we have marked slow=False. Which tells          # the module that the converted audio should 
 # have a high speed
 #myobj = gTTS(text=bot_message, lang=language, slow=False)
 # Saving the converted audio in a mp3 file named         # welcome 
 #myobj.save("./welcome.mp3")
 

 return bot_message


#Step 5 - Send Message Function
def send_message(message): 
  print(colored( user_template.format(message),'white')) 
  #print(colored( message,'white')) 
  response = respond(message) 
  #print(f"{bcolors.WARNING}" , bot_template.format(response))

  msg=random.choice(welcomesentences) + ' :' +user_name + ' [' + message + ']'
  print(colored(msg,'green'))
  print(colored( bot_template.format(response), random.choice(clrs)))

  import webbrowser
  import os
  print(message)
  if "fees" in message.lower():
   # to open/create a new html file in the write mode
   f = open('fees.html', 'w')
   # the html code which will go in the file GFG.html
   html_template = " <html> <head><link rel='stylesheet' href='css/bootstrap.min.css'>  <script src='css/jquery.min.js'></script>  <script src='css/bootstrap.min.js'></script>  <link rel='stylesheet' href='css/all.css'>  <link rel='stylesheet' type='text/css' href='style.css' /></head> <body><br/><br/><table border='1' class='table table-striped table-hover table-bordered' ><tr><th colspan='5' style='text-align:center'>FEES DETAILS</th></tr><tr><td>UG:   1)B.Sc.IT [12000]/Sem, </td><td>2)B.Sc.CS [12000]/Sem, </td><td>    3)BCA [9000]/Sem, </td><td>    4)B.Com(CA) [8000]/Sem, </td><td>    5)B.Com(CS) [8000]/Sem \n\nPG: </td></tr><tr><td>    1)M.Sc.IT [18000]/Sem, </td><td>   2)M.Sc.CS [18000]/Sem, </td><td>    3)MCA [18000]/Sem, </td><td>    4)M.Com(CA) [16000]/Sem, </td><td>    5)M.Com(CS) [16000]/Sem]</td></tr></table> </body> </html>"
   # writing the code into the file
   f.write(html_template)
   # close the file
   f.close()
  
   # 1st method how to open html files in chrome using
   filename = 'file:///'+os.getcwd()+'/' + 'fees.html'
   webbrowser.open_new_tab(filename)

name = "Funny Bot 101" 
weather = "rainy" 
mood = "Happy"
responses ={"a":["a"],
"whats your name?": [ "They call me {0}".format(name),
"I usually go by {0}".format(name), "My name is the {0}".format(name) ],
"whats todays weather?": [ "The weather is {0}".format(weather), "Its {0} today".format(weather), "Let me check, it looks {0} today".format(weather) ],
"weather": [ "The weather is {0}".format(weather), "Its {0} today".format(weather), "Let me check, it looks {0} today".format(weather) ],
"Are you a robot?": [ "What do you think?", "Maybe yes, maybe no!", "Yes, I am a robot with human feelings." ],
"are you a robot?": [ "What do you think?", "Maybe yes, maybe no!", "Yes, I am a robot with human feelings." ],
"how are you?": [ "I am feeling {0}".format(mood), "{0} How about you?".format(mood), "I am {0} How about yourself?".format(mood) ],
"Hey Are you there?": ["What do you mean by saying nothing?", "Sometimes saying nothing" ],
"Course Details:":["UG: \n    1)B.Sc.IT, \n    2)B.Sc.CS, \n    3)BCA, \n    4)B.Com(CA), \n    5)B.Com(CS) \n\nPG: \n    1)M.Sc.IT, \n    2)M.Sc.CS, \n    3)MCA, \n    4)M.Com(CA), \n    5)M.Com(CS)"],
"Department Details:":["UG: \n    1)B.Sc, \n    2)B.A, \n    3)BCA, \n    4)Commerce \n\nPG: \n    1)M.Sc, \n    2)M.A, \n    3)MCA, \n    4)Commerce"],
"Fees Details:":["Refer the fees details in page opened in browser:\nUG: \n    1)B.Sc.IT [12000]/Sem, \n    2)B.Sc.CS [12000]/Sem, \n    3)BCA [9000]/Sem, \n    4)B.Com(CA) [8000]/Sem, \n    5)B.Com(CS) [8000]/Sem \n\nPG: \n    1)M.Sc.IT [18000]/Sem, \n    2)M.Sc.CS [18000]/Sem, \n    3)MCA [18000]/Sem, \n    4)M.Com(CA) [16000]/Sem, \n    5)M.Com(CS) [16000]/Sem"],
"Placement Details:":["Companies for UG: \n    1)B.Sc.IT (Wipro, TCS,CTS), \n    2)B.Sc.CS (Wipro, TCS,CTS), \n    3)BCA (Wipro, TCS,CTS), \n    4)B.Com(CA) (ICCII Bank, RG Poultry, Axis Bank), \n    5)B.Com(CS)  (ICCII Bank, RG Poultry, Axis Bank)\n\nCompanies for PG: \n    1)M.Sc.IT (Wipro, TCS,CTS, Infosys, Accenture), \n    2)M.Sc.CS (Wipro, TCS,CTS), \n  3)MCA (Wipro, TCS,CTS, Infosys, Accenture), \n    4)M.Com(CA) (ICCII Bank, RG Poultry, Axis Bank), \n    5)M.Com(CS)  (ICCII Bank, RG Poultry, Axis Bank)"],
"Hostel Details:":["Hostel Fees  Per Year Rs. 15000 For UG: \n [2 Students per room]   [Non Veg: Rs. 500 Extra/Month]. \n\nHostel Fees Per Year Rs. 15000 For PG: \n[2 Students per room]  [Non Veg: Rs. 500 Extra/Month]."],
"Hostel Details:":["Hostel Fees  Per Year Rs. 15000 For UG: \n [2 Students per room]   [Non Veg: Rs. 500 Extra/Month]. \n\nHostel Fees Per Year Rs. 15000 For PG: \n[2 Students per room]  [Non Veg: Rs. 500 Extra/Month]."],
"welcome": welcomesentences,
"University Details:": ["We are affiliated to Anna University"],
"Ragging Details:": ["We strictly prohibit ragging. Sentence to Jail is also possible"],
"Sports Details:": ["State level and District level sports are available for all year students"],
"I am happy:":["Cheers. Enjoy the moment.","Go for a movie","Enjoy weekend"],
"I am sad:":["Cool. Dont worry.","Listen melody songs","Go for a walk"],
"Kongu:":["Erode.","KEC Autonomous"],
"default": ["Try again"],
"ai videos": [
("AI Introduction - YouTube", "https://www.youtube.com/watch?v=JMUxmLyrhSk"),
("Machine Learning Basics", "https://www.youtube.com/watch?v=GwIo3gDZCVQ"),
("Deep Learning Explained", "https://www.youtube.com/watch?v=aircAruvnKk"),
("AI Full Course", "https://www.youtube.com/watch?v=8mAITcNt710"),
("AI for Beginners", "https://www.youtube.com/watch?v=2ePf9rue1Ao")
],

"language tutor": [
("Duolingo", "https://www.duolingo.com"),
("Babbel", "https://www.babbel.com"),
("Busuu", "https://www.busuu.com"),
("Memrise", "https://www.memrise.com"),
("HelloTalk", "https://www.hellotalk.com")
],

"gpt": [
("ChatGPT", "https://chat.openai.com"),
("Perplexity AI", "https://www.perplexity.ai"),
("Claude AI", "https://claude.ai"),
("Google Gemini", "https://gemini.google.com"),
("Microsoft Copilot", "https://copilot.microsoft.com")
]




}	 

import webbrowser

def open_link(url):
    webbrowser.open(url)

def show_learning_resources(topic):

    if topic in responses:

        txt.insert("end", "\nRecommended Resources:\n\n")

        count = 0

        for title, url in responses[topic]:

            tag_name = "link" + str(count)
            count += 1

            start = txt.index("end")

            txt.insert("end", title + "\n")

            end = txt.index("end")

            txt.tag_add(tag_name, start, end)

            txt.tag_config(tag_name, foreground="blue", underline=1)

            txt.tag_bind(tag_name, "<Enter>", lambda e: txt.config(cursor="hand2"))
            txt.tag_bind(tag_name, "<Leave>", lambda e: txt.config(cursor=""))

            txt.tag_bind(tag_name, "<Button-1>", lambda e, link=url: open_link(link))
#Step 4
def related(x_text): 
  y_text = ""
  if "name" in x_text: 
    y_text = "whats your name?"
    print('y   text', y_text)

  if "course" in x_text: 
    y_text = "Course Details:"
  for z_text in coursesentences:
       if z_text in x_text: 
          y_text = "Course Details:"

  if "department" in x_text: 
    y_text = "Department Details:"
  for z_text in departmentsentences:
       if z_text in x_text: 
          y_text = "Department Details:"

  if "fees" in x_text: 
    y_text = "Fees Details:"
  for z_text in feessentences:
       if z_text in x_text: 
          y_text = "Fees Details:"

  if "hostel" in x_text: 
    y_text = "Hostel Details:"
  for z_text in hostelsentences:
       if z_text in x_text: 
          y_text = "Hostel Details:"
  """
  if "department" in x_text: 
    y_text = "Department Details:"
  for z_text in departmentsentences:
       if z_text in x_text: 
          y_text = "Department Details:"
  """
  if "companies" in x_text or  "company" in x_text or "placement" in x_text : 
     y_text = "Placement Details:"
     for z_text in placementsentences:
       if z_text in x_text: 
          y_text = "Placement Details:"
  if "university" in x_text  : 
     y_text = "University Details:"
  if "happy" in x_text  : 
     y_text = "I am happy:"
  if "sad" in x_text  : 
     y_text = "I am sad:"
    
  #for z_text in placementsentences:
     #  if z_text in x_text: 
     #     y_text = "Placement Details:"
  if "ragging" in x_text  : 
     y_text = "Ragging Details:"
     #for z_text in placementsentences:
     #  if z_text in x_text: 
     #     y_text = "Placement Details:"
  if "sport" in x_text  or  "sports" in x_text : 
     y_text = "Sports Details:"
     #for z_text in placementsentences:
     #  if z_text in x_text: 
     #     y_text = "Placement Details:"
  elif "weather" in x_text: 
    y_text = "whats todays weather?"
  elif "robot" in x_text: 
    y_text = "are you a robot?"
  elif "how are" in x_text: 
    y_text = "how are you?"
  elif "ai videos" in x_text:
    show_learning_resources("ai videos")

  elif "language tutor" in x_text:
     
    show_learning_resources("language tutor")

  elif "gpt" in x_text:
    show_learning_resources("gpt")
  #else: 
  return y_text
# Send function
def send():
	send = "You -> " + e.get()
	txt.insert(END, "\n" + send)
	user = e.get().lower()
	related_text = related(user) 
                    #send_message(related_text)
	txt.insert(END, "\n" + "Bot -> " + related_text )
	#playsound("./welcome.mp3")
	mess=respond(related_text)
	if (user == "hello"):
		txt.insert(END, "\n" + "Bot -> Hi there, how can I help?")

	elif (user == "hi" or user == "hii" or user == "hiiii"):
		txt.insert(END, "\n" + "Bot -> Hi there, what can I do for you?")

	elif (user == "how are you"):
		txt.insert(END, "\n" + "Bot -> fine! and you")

	elif (user == "fine" or user == "i am good" or user == "i am doing good"):
		txt.insert(END, "\n" + "Bot -> Great! how can I help you.")

	elif (user == "thanks" or user == "thank you" or user == "now its my time"):
		txt.insert(END, "\n" + "Bot -> My pleasure !")

	elif (user == "what do you sell" or user == "what kinds of items are there" or user == "have you something"):
		txt.insert(END, "\n" + "Bot -> We have coffee and tea")

	elif (user == "tell me a joke" or user == "tell me something funny" or user == "crack a funny line"):
		txt.insert(
			END, "\n" + "Bot -> What did the buffalo say when his son left for college? Bison.! ")

	elif (user == "goodbye" or user == "see you later" or user == "see yaa"):
		txt.insert(END, "\n" + "Bot -> Have a nice day!")
		root.update()
		time.sleep(5)
		exit()
	else: #if (user == related_text):
	      txt.insert(END, "\n" + "Bot -> " + mess)
	#else:
	#	txt.insert(END, "\n" + "Bot -> Sorry! I didn't understand that")
	txt.see(tk.END)
	e.delete(0, END)

print('What\'s your name')
nam=input()
print('Hi',nam)
lable1 = Label(root, bg=BG_COLOR, fg=TEXT_COLOR, text="Welcome " + nam, font=FONT_BOLD, pady=10, width=20, height=1).grid(
	row=0)

txt = Text(root, bg=BG_COLOR, fg=TEXT_COLOR, font=FONT, width=60)
txt.grid(row=1, column=0, columnspan=2)

scrollbar = Scrollbar(txt)
scrollbar.place(relheight=1, relx=0.974)
txt.config(state="normal")
e = Entry(root, bg="#2C3E50", fg=TEXT_COLOR, font=FONT, width=55)
e.grid(row=2, column=0)

send = Button(root, text="Send", font=FONT_BOLD, bg=BG_GRAY,
			command=send).grid(row=2, column=1)
e.focus_set()
root.mainloop()
