import random
import os
os.system('color')
from termcolor import colored
print (colored('hello', 'red'), colored('world', 'green'))


print("BOT: What do you want me to call you?")
user_name = input()
bot_template = "BOT : \n    {0}"
user_template = user_name + " :\n      {0}"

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
"default": ["this is a default 2message"]}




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
  elif "department" in x_text: 
    y_text = "Department Details:"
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
  print(colored( message,'white')) 
  response = respond(message) 
  #print(f"{bcolors.WARNING}" , bot_template.format(response))
  print('Hi :',user_name)
  print(colored( bot_template.format(response), 'yellow'))

#Final Step - Testing the ChatBot

while 1: 
  my_input = input() 
  my_input = my_input.lower() 
  related_text = related(my_input) 
  
  send_message(related_text)
  if my_input == "exit" or my_input == "stop" or my_input == "end" or my_input == "bye": 
    break