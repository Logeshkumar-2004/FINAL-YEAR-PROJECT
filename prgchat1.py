import random
import os
os.system('color')
from termcolor import colored
print (colored('hello', 'red'), colored('world', 'green'))
clrs=['red','green','yellow']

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

print("BOT: What do you want me to call you?")
user_name = input()
bot_template = "BOT : \n {0}"
user_template =user_name + " :\n      {0}"

class bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'



#Step 2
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
"default": ["Try again"]}

#NSS
#NCC
#Visitors
#Tour
#Training
#Sports
#culturals




#responses = { "whats your name?": [ "They call me {0}".format(name), "I usually go by {0}".format(name), "My name is the {0}".format(name) ],"what's oday's weather?": [ "The weather is {0}".format(weather), "Its {0} today".format(weather), "Let me check, it looks {0} today".format(weather) ],"Are you a obot?": [ "What do you think?", Maybe yes, maybe no!", "Yes, I am a robot with human feelings.", ],"how are you?": [ "I am feeling {0}".format(mood), "{0}! How about you?".format(mood), "I am {0}! How about yourself?".format(mood), ],"how are you?": [ "I am feeling {0}".format(mood), "{0}! How about you?".format(mood), "I am {0}! How about yourself?".format(mood), ],"default": ["this is a default message"] }


#Step 3
def respond(message):
 #print(message+ "in response?")
 if message in responses: 
    bot_message = random.choice(responses[message])
    #print(bot_message)
 else: 
    bot_message = random.choice(responses["default"])
 return bot_message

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
          y_text = "Fees Details:"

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

  if "department" in x_text: 
    y_text = "Department Details:"
  for z_text in departmentsentences:
       if z_text in x_text: 
          y_text = "Department Details:"

  if "companies" in x_text or  "company" in x_text or "placement" in x_text : 
     y_text = "Placement Details:"
     for z_text in placementsentences:
       if z_text in x_text: 
          y_text = "Placement Details:"


  elif "weather" in x_text: 
    y_text = "whats todays weather?"
  elif "robot" in x_text: 
    y_text = "are you a robot?"
  elif "how are" in x_text: 
    y_text = "how are you?"
  #else: 
  return y_text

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


#------------------
#Final Step - Testing the ChatBot
os.system('cls')
print('Question:',end='')
while 1: 
  my_input = input() 
  my_input = my_input.lower() 
  related_text = related(my_input) 
  send_message(related_text)
  print('Question:',end='')
  if my_input == "exit" or my_input == "stop" or my_input == "end" or my_input == "bye"  or my_input == "":  
    break