from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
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
responses ={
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
"default": ["Try again"]


}	 
learning_resources = {

    "gpt": [
        ("ChatGPT", "https://chat.openai.com"),
        ("Perplexity AI", "https://www.perplexity.ai"),
        ("Claude AI", "https://claude.ai"),
        ("Google Gemini", "https://gemini.google.com"),
        ("Microsoft Copilot", "https://copilot.microsoft.com")
    ],

    "ai videos": [
        ("AI Introduction", "https://www.youtube.com/watch?v=JMUxmLyrhSk"),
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

    "python tutorials": [
        ("Python Official Docs", "https://docs.python.org/3/"),
        ("Learn Python - Full Course for Beginners", "https://www.youtube.com/watch?v=rfscVS0vtbw"),
        ("Real Python", "https://realpython.com/"),
        ("Python Crash Course", "https://nostarch.com/pythoncrashcourse2e"),
        ("W3Schools Python", "https://www.w3schools.com/python/")
    ],

    "web development": [
        ("MDN Web Docs", "https://developer.mozilla.org/en-US/"),
        ("freeCodeCamp", "https://www.freecodecamp.org/"),
        ("The Odin Project", "https://www.theodinproject.com/"),
        ("Frontend Mentor", "https://www.frontendmentor.io/"),
        ("CSS-Tricks", "https://css-tricks.com/")
    ],

    "data science": [
        ("Kaggle Learn", "https://www.kaggle.com/learn"),
        ("DataCamp", "https://www.datacamp.com/"),
        ("Analytics Vidhya", "https://www.analyticsvidhya.com/"),
        ("Coursera Data Science", "https://www.coursera.org/specializations/jhu-data-science"),
        ("IBM Data Science", "https://www.ibm.com/training/data-science")
    ],

    "machine learning": [
        ("Scikit-Learn Docs", "https://scikit-learn.org/stable/"),
        ("TensorFlow Tutorials", "https://www.tensorflow.org/tutorials"),
        ("PyTorch Tutorials", "https://pytorch.org/tutorials/"),
        ("DeepLearning.AI", "https://www.deeplearning.ai/"),
        ("Fast.ai", "https://www.fast.ai/")
    ],

    "cloud platforms": [
        ("AWS Training", "https://aws.amazon.com/training/"),
        ("Google Cloud Training", "https://cloud.google.com/training"),
        ("Microsoft Azure Learning", "https://learn.microsoft.com/en-us/training/"),
        ("IBM Cloud Learn Hub", "https://www.ibm.com/cloud/learn"),
        ("Oracle Cloud Training", "https://education.oracle.com/")
    ],

    "cybersecurity": [
        ("Cybrary", "https://www.cybrary.it/"),
        ("Hack The Box", "https://www.hackthebox.eu/"),
        ("TryHackMe", "https://tryhackme.com/"),
        ("OWASP", "https://owasp.org/"),
        ("Infosec Institute", "https://www.infosecinstitute.com/")
    ],

    "blockchain & crypto": [
        ("Ethereum Docs", "https://ethereum.org/en/developers/docs/"),
        ("Solana Docs", "https://docs.solana.com/"),
        ("Bitcoin Whitepaper", "https://bitcoin.org/bitcoin.pdf"),
        ("CryptoZombies", "https://cryptozombies.io/"),
        ("Binance Academy", "https://academy.binance.com/")
    ],

    "ai ethics": [
        ("AI Ethics Guidelines Global Inventory", "https://algorithmwatch.org/en/project/ai-ethics-guidelines-global-inventory/"),
        ("MIT AI Ethics", "https://www.media.mit.edu/projects/ethics-of-ai/overview/"),
        ("IEEE AI Ethics", "https://ethicsinaction.ieee.org/"),
        ("Partnership on AI", "https://www.partnershiponai.org/"),
        ("AI Now Institute", "https://ainowinstitute.org/")
    ],

    "robotics": [
        ("ROS Tutorials", "https://docs.ros.org/en/foxy/Tutorials.html"),
        ("Robot Academy", "https://robotacademy.net.au/"),
        ("MIT Robotics", "https://robotics.mit.edu/"),
        ("Coursera Robotics Specialization", "https://www.coursera.org/specializations/robotics"),
        ("Stanford Robotics Lab", "http://robotics.stanford.edu/")
    ],

    "productivity tools": [
        ("Notion", "https://www.notion.so/"),
        ("Todoist", "https://todoist.com/"),
        ("Trello", "https://trello.com/"),
        ("Asana", "https://asana.com/"),
        ("ClickUp", "https://clickup.com/")
    ],

    "math resources": [
        ("Khan Academy", "https://www.khanacademy.org/math"),
        ("PatrickJMT", "https://www.youtube.com/user/patrickJMT"),
        ("Paul's Online Math Notes", "https://tutorial.math.lamar.edu/"),
        ("MIT OpenCourseWare Math", "https://ocw.mit.edu/courses/mathematics/"),
        ("Art of Problem Solving", "https://artofproblemsolving.com/")
    ],

    "physics resources": [
        ("HyperPhysics", "http://hyperphysics.phy-astr.gsu.edu/"),
        ("Physics Classroom", "https://www.physicsclassroom.com/"),
        ("Feynman Lectures", "http://www.feynmanlectures.caltech.edu/"),
        ("MIT OpenCourseWare Physics", "https://ocw.mit.edu/courses/physics/"),
        ("MinutePhysics", "https://www.youtube.com/user/minutephysics")
    ],

    "chemistry resources": [
        ("Khan Academy Chemistry", "https://www.khanacademy.org/science/chemistry"),
        ("Chemguide", "https://www.chemguide.co.uk/"),
        ("Royal Society of Chemistry", "https://www.rsc.org/"),
        ("Coursera Chemistry", "https://www.coursera.org/browse/physical-science-and-engineering/chemistry"),
        ("MIT OpenCourseWare Chemistry", "https://ocw.mit.edu/courses/chemistry/")
    ],

    "history & culture": [
        ("CrashCourse History", "https://www.youtube.com/playlist?list=PL8dPuuaLjXtPHzzYuWy6fYEaX9mQQ8oGr"),
        ("Khan Academy History", "https://www.khanacademy.org/humanities/world-history"),
        ("HistoryExtra", "https://www.historyextra.com/"),
        ("BBC History", "https://www.bbc.co.uk/history"),
        ("Smithsonian History", "https://www.si.edu/spotlight/history")
    ],

    "economics & finance": [
        ("Investopedia", "https://www.investopedia.com/"),
        ("Khan Academy Economics", "https://www.khanacademy.org/economics-finance-domain"),
        ("Coursera Economics", "https://www.coursera.org/browse/business/economics"),
        ("MIT OpenCourseWare Economics", "https://ocw.mit.edu/courses/economics/"),
        ("The Economist Learning", "https://www.economist.com/learning")
    ],

    "career development": [
        ("LinkedIn Learning", "https://www.linkedin.com/learning/"),
        ("Coursera Career Courses", "https://www.coursera.org/"),
        ("Udemy Career Courses", "https://www.udemy.com/"),
        ("Skillshare", "https://www.skillshare.com/"),
        ("Indeed Career Guide", "https://www.indeed.com/career-advice")
    ]
}
learning_resources2 = {
    "digital marketing": "Digital marketing involves promoting products or services using online channels like social media, search engines, and email campaigns. Learning this skill helps you understand consumer behavior and create effective advertising strategies. It is essential for businesses aiming to grow their online presence.",

    "graphic design": "Graphic design focuses on creating visual content using typography, images, and colors. Designers work on logos, brochures, websites, and social media content to communicate messages effectively. Mastering graphic design allows you to combine creativity with practical communication.",

    "mobile app development": "Mobile app development teaches how to build applications for smartphones and tablets. It includes learning programming languages, app architecture, and user interface design. Skilled developers can create apps that are both functional and engaging.",

    "cloud security": "Cloud security involves protecting data, applications, and networks hosted on cloud platforms. It covers topics like encryption, access control, and threat management. Understanding cloud security is crucial for safely deploying and managing cloud-based services.",

    "quantum computing": "Quantum computing is a new paradigm that uses quantum bits to perform computations beyond classical computers. Learning quantum computing involves understanding superposition, entanglement, and quantum algorithms. It has potential applications in cryptography, optimization, and scientific simulations.",

    "virtual reality": "Virtual reality (VR) immerses users in a simulated digital environment using headsets and motion tracking. VR is applied in gaming, education, and training simulations. Learning VR development helps create interactive and immersive experiences.",

    "augmented reality": "Augmented reality (AR) overlays digital information onto the real world using smartphones or AR glasses. It is used in apps, advertising, education, and industrial training. Studying AR enables designers to enhance real-world experiences with interactive digital content.",

    "big data analytics": "Big data analytics involves examining large datasets to discover patterns, trends, and insights. It includes tools like Hadoop, Spark, and data visualization platforms. Professionals use big data analytics to make data-driven business decisions.",

    "internet of things": "The Internet of Things (IoT) connects everyday devices to the internet, enabling communication and automation. IoT is used in smart homes, healthcare, and industrial applications. Learning IoT development combines hardware, software, and data analytics skills.",

    "blockchain development": "Blockchain development focuses on building decentralized systems for secure and transparent transactions. It includes cryptocurrencies, smart contracts, and distributed applications. Mastery of blockchain opens opportunities in finance, supply chain, and digital assets.",

    "cyber law": "Cyber law covers the legal aspects of internet use, including privacy, intellectual property, and cybersecurity regulations. Knowledge of cyber law is important for compliance and protecting digital assets. It guides individuals and businesses in responsible online conduct.",

    "robotic process automation": "Robotic Process Automation (RPA) automates repetitive business tasks using software bots. Learning RPA helps increase efficiency and reduce human errors in operations. It is widely applied in finance, HR, and customer service processes.",

    "game development": "Game development teaches designing and creating interactive video games. It combines programming, storytelling, graphics, and sound design. Developing games requires both creative and technical skills to build engaging experiences.",

    "data visualization": "Data visualization transforms complex datasets into visual formats like charts and graphs. It helps communicate insights clearly to stakeholders. Learning data visualization is essential for analysts, marketers, and decision-makers.",

    "software testing": "Software testing ensures applications are free of defects and function as intended. It covers manual testing, automated testing, and quality assurance practices. Effective testing improves software reliability and user satisfaction.",

    "natural sciences": "Natural sciences include physics, chemistry, biology, and earth sciences. Studying them provides a fundamental understanding of the physical world and life processes. Knowledge of natural sciences is essential for research, education, and applied sciences.",

    "psychology basics": "Psychology explores human behavior, emotions, and mental processes. Learning psychology basics helps understand motivation, cognition, and interpersonal relationships. It is useful in careers, personal growth, and mental health awareness.",

    "creative writing": "Creative writing focuses on expressing ideas through fiction, poetry, or personal narratives. It emphasizes storytelling, character development, and literary techniques. Practicing creative writing enhances imagination, communication, and self-expression.",

    "financial literacy": "Financial literacy teaches how to manage money, budgeting, investing, and saving. Understanding personal finance helps make informed financial decisions and achieve long-term goals. It is a vital life skill for economic independence.",

    "public speaking": "Public speaking develops confidence and effective communication in front of an audience. It includes organizing ideas, engaging listeners, and using body language effectively. Mastering public speaking benefits professional, academic, and personal life."
}

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import random
import re

queriesnew =[
    "Appointment Details",
    "What is the appointment time for Neurologist Doctor?",
    "When can I meet the Cardiologist?",
    "What are the consulting hours of the Dermatologist?",
    "At what time can I see the Pediatrician?",
    "When is the Gynecologist available?",
    "What is the appointment slot for Orthopedic Doctor?",
    "Can I book an evening appointment with the Dentist?",
    "What time is the General Physician available?",
    "When can I consult the Psychiatrist?",
    "What is the schedule for the Ophthalmologist?",
    "When is the Urologist available for consultation?",
    "What are the timings of the ENT specialist?",
    "At what time can I see the Oncologist?",
    "What is the appointment time for Endocrinologist?",
    "When is the Gastroenterologist available?",
    "What are the working hours of the Physiotherapist?",
    "When can I consult the Pulmonologist?",
    "What is the appointment slot for the Nephrologist?",
    "At what time can I meet the Rheumatologist?",
    "What are the consulting hours of the Dietitian?",
    "When can I book an appointment with the Surgeon?",
    "What is the available time for the Pathologist?",
    "When can I meet the Radiologist?",
    "What are the timings for the Chiropractor?",
    "When is the Homeopathy doctor available?",
    "What is the appointment schedule for the Ayurvedic doctor?",
    "At what time can I consult the Speech Therapist?",
    "When can I see the Occupational Therapist?",
    "What is the schedule for the Plastic Surgeon?",
    "When is the Immunologist available?",
    "How to manage anxiety at home?",
    "What can I do for constant stress?",
    "How to sleep better with racing thoughts?",
    "What is the best way to handle panic attacks?",
    "How can I stop overthinking too much?",
    "What should I do if I feel sad all the time?",
    "How to improve concentration while studying?",
    "What to do when I feel very lonely?",
    "How can I control anger quickly?",
    "What are natural ways to reduce depression?",
    "How do I know if I need therapy?",
    "What to do if I feel emotionally exhausted?",
    "How to stop negative thoughts?",
    "What can I do when I lose interest in everything?",
    "How to stay calm before exams?",
    "What to do when I feel socially anxious?",
    "How to motivate myself when I feel lazy?",
    "How can I deal with workplace stress?",
    "What should I do if I feel worthless?",
    "How to reduce screen addiction?",
    "What to do if I can’t control crying?",
    "How to improve self-confidence?",
    "What can I do when I feel hopeless?",
    "How to manage fear of failure?",
    "What should I do if I feel mentally tired?",
    "How can I control mood swings?",
    "What to do when I feel overwhelmed?",
    "How to practice mindfulness easily?",
    "What should I do if I feel isolated?",
    "How to stay positive during tough times?",
"What tablet can I take for fever?",
    "How to reduce headache quickly?",
    "What is the best medicine for stomach pain?",
    "How to control high blood pressure?",
    "Which tablet is good for cough?",
    "What to do if I have chest pain?",
    "How to treat throat infection?",
    "What medicine helps in vomiting?",
    "What should I do for loose motion?",
    "Which tablet can I take for allergy?",
    "How to cure gas trouble?",
    "What to do for back pain?",
    "What tablet helps in acidity?",
    "How to reduce cold and running nose?",
    "What medicine can I use for ear pain?",
    "What to take for sleeplessness?",
    "How to manage diabetes naturally?",
    "What tablet is used for tooth pain?",
    "What medicine is good for joint pain?",
    "How to treat skin rashes?",
    "Which medicine helps in migraine?",
    "What should I do for constipation?",
    "How to stop hair fall?",
    "What to take for eye redness?",
    "What medicine helps in anxiety?",
    "How to treat urinary infection?",
    "What to do for throat dryness?",
    "Which tablet is good for muscle pain?",
    "What should I take for dizziness?",
    "How to improve immunity quickly?",
'What is your name',
'How are you?',
'How to increase weight by workout?',
'How to increase weight by diet?',
'Gain Weight',
'Loss Weight',
'What are the benefits of regular exercise?  ',
'How can I create a balanced workout routine?  ',
'What is the best time of day to exercise?  ',
'How can I improve my cardiovascular endurance?  ',
'What are some effective exercises for weight loss?  ',
'How can I build muscle mass effectively?  ',
'What is the importance of warming up before a workout?  ',
'How much water should I drink during exercise?  ',
'What are the best post-workout recovery practices?  ',
'How can I stay motivated to work out regularly?  ',
'What are some beginner-friendly exercises for strength training?  ',
'How can I safely increase the intensity of my workouts?  ',
'What is the role of nutrition in fitness?  ',
'How do I know if I am overtraining?  ',
'What are some tips for improving flexibility?  ',
'How does sleep affect fitness and recovery?  ',
'What are some exercises to strengthen the core?  ',
'How can I prevent workout injuries?  ',
'What are the benefits of high-intensity interval training (HIIT)?  ',
'How often should I change my workout routine?  ',
'What are some effective exercises for improving balance?  ',
'How can I incorporate fitness into a busy schedule?  ',
'What is the importance of proper breathing during exercise?  ',
'How can I measure progress in my fitness journey?  ',
'What are some fun activities to stay active?  '
'आपका नाम क्या है',
'आप कैसे हैं?',
'वर्कआउट से वजन कैसे बढ़ाएँ?',
'डाइट से वजन कैसे बढ़ाएँ?',
'वजन बढ़ाएँ',
'वजन घटाएँ',
'नियमित व्यायाम के क्या लाभ हैं?',
'मैं एक संतुलित वर्कआउट रूटीन कैसे बना सकता हूँ?',
'व्यायाम करने के लिए दिन का सबसे अच्छा समय क्या है?',
'मैं अपने कार्डियोवैस्कुलर धीरज को कैसे सुधार सकता हूँ?',
'वजन घटाने के लिए कुछ प्रभावी व्यायाम क्या हैं?',
'मैं प्रभावी रूप से मांसपेशियों का निर्माण कैसे कर सकता हूँ?',
'वर्कआउट से पहले वार्मअप करने का क्या महत्व है?',
'व्यायाम के दौरान मुझे कितना पानी पीना चाहिए?',
'वर्कआउट के बाद रिकवरी के लिए सबसे अच्छे तरीके क्या हैं?',
'मैं नियमित रूप से वर्कआउट करने के लिए कैसे प्रेरित रह सकता हूँ?',
'शक्ति प्रशिक्षण के लिए कुछ शुरुआती-अनुकूल व्यायाम क्या हैं?',
'मैं अपने वर्कआउट की तीव्रता को सुरक्षित रूप से कैसे बढ़ा सकता हूँ?',
'फिटनेस में पोषण की क्या भूमिका है? ',
'मुझे कैसे पता चलेगा कि मैं ओवरट्रेनिंग कर रहा हूँ? ',
'लचीलेपन को बेहतर बनाने के लिए कुछ सुझाव क्या हैं? ',
'नींद फिटनेस और रिकवरी को कैसे प्रभावित करती है? ',
'कोर को मजबूत करने के लिए कुछ व्यायाम क्या हैं? ',
'मैं वर्कआउट की चोटों को कैसे रोक सकता हूँ? ',
'उच्च-तीव्रता अंतराल प्रशिक्षण (HIIT) के क्या लाभ हैं? ',
'मुझे अपने वर्कआउट रूटीन को कितनी बार बदलना चाहिए? ',
'संतुलन में सुधार के लिए कुछ प्रभावी व्यायाम क्या हैं? ',
'मैं व्यस्त शेड्यूल में फिटनेस को कैसे शामिल कर सकता हूँ? ',
'व्यायाम के दौरान उचित साँस लेने का क्या महत्व है? ',
'मैं अपनी फिटनेस यात्रा में प्रगति को कैसे माप सकता हूँ? ',
'सक्रिय रहने के लिए कुछ मज़ेदार गतिविधियाँ क्या हैं? ',
'உன் பெயர் என்ன',
'எப்படி இருக்கிறாய்?',
'உடற்பயிற்சி மூலம் உடல் எடையை அதிகரிப்பது எப்படி?',
'உணவால் உடல் எடையை அதிகரிப்பது எப்படி?',
'எடை அதிகரிப்பு',
'எடை இழப்பு',
'வழக்கமான உடற்பயிற்சியின் நன்மைகள் என்ன? ',
'ஒரு சீரான உடற்பயிற்சியை நான் எப்படி உருவாக்குவது? ',
'உடற்பயிற்சி செய்வதற்கு நாளின் சிறந்த நேரம் எது? ',
'எனது இருதய சகிப்புத்தன்மையை எவ்வாறு மேம்படுத்துவது? ',
'எடை இழப்புக்கான சில பயனுள்ள பயிற்சிகள் யாவை? ',
'எப்படி திறம்பட தசையை உருவாக்குவது? ',
'வொர்க்அவுட்டுக்கு முன் வார்ம் அப் செய்வதன் முக்கியத்துவம் என்ன? ',
'உடற்பயிற்சியின் போது நான் எவ்வளவு தண்ணீர் குடிக்க வேண்டும்? ',
'வொர்க்அவுட்டிற்குப் பின் சிறந்த மீட்பு நடைமுறைகள் யாவை? ',
'தொடர்ந்து வேலை செய்ய நான் எப்படி உந்துதலாக இருக்க முடியும்? ',
'வலிமை பயிற்சிக்கான சில தொடக்க நட்பு பயிற்சிகள் யாவை? ',
'எனது உடற்பயிற்சிகளின் தீவிரத்தை நான் எவ்வாறு பாதுகாப்பாக அதிகரிக்க முடியும்? ',
'உடற்பயிற்சியில் ஊட்டச்சத்தின் பங்கு என்ன? ',
'நான் அதிகமாகப் பயிற்சி செய்கிறேன் என்றால் எனக்கு எப்படித் தெரியும்? ',
'நெகிழ்வுத்தன்மையை மேம்படுத்துவதற்கான சில குறிப்புகள் என்ன? ',
'உறக்கம் எவ்வாறு உடற்தகுதி மற்றும் மீட்சியை பாதிக்கிறது? ',
'கருவை வலுப்படுத்த சில பயிற்சிகள் என்ன? ',
'ஒர்க்அவுட் காயங்களை நான் எவ்வாறு தடுக்க முடியும்? ',
'உயர்-தீவிர இடைவெளி பயிற்சியின் (HIIT) நன்மைகள் என்ன? ',
'எவ்வளவு அடிக்கடி எனது வொர்க்அவுட்டை மாற்ற வேண்டும்? ',
'சமநிலையை மேம்படுத்துவதற்கான சில பயனுள்ள பயிற்சிகள் யாவை? ',
'பிஸியான கால அட்டவணையில் உடற்தகுதியை நான் எவ்வாறு இணைப்பது? ',
'உடற்பயிற்சியின் போது சரியான சுவாசத்தின் முக்கியத்துவம் என்ன? ',
'எனது உடற்பயிற்சி பயணத்தின் முன்னேற்றத்தை எவ்வாறு அளவிடுவது? ',
'சுறுசுறுப்பாக இருக்க சில வேடிக்கையான நடவடிக்கைகள் என்ன? '

]
leng=len(queriesnew)
for i in range(0,leng):
  queriesnew[i] = queriesnew[i].replace("(", "").replace(")", "")
  queriesnew[i] = queriesnew[i].replace("PMYK", "").replace("PMKY", "")
  queriesnew[i] = queriesnew[i].replace("KISAN", "").replace("KISAN", "")
  queriesnew[i] = queriesnew[i].replace("ISMA", "").replace("ISAM", "")
  queriesnew[i] = queriesnew[i].replace("SMEA", "").replace("SMAE", "")
  queriesnew[i] = queriesnew[i].replace("mandri", "").replace("mantri", "")
  queriesnew[i] = queriesnew[i].replace("prathan", "").replace("pradhan", "")
  queriesnew[i] = queriesnew[i].replace("irigation", "").replace("irrigation", "")
  queriesnew[i] = queriesnew[i].replace("sex ", "").replace("fuck ", "")
  queriesnew[i] = queriesnew[i].replace("select ", "").replace("delete ", "")
  queriesnew[i] = queriesnew[i].replace("alter ", "").replace("drop ", "")
  queriesnew[i] = queriesnew[i].replace("update ", "").replace("-- ", "")


responsesnew =[
   """
<h2>Appointment Request Time Details</h2>
<br/>
 <b>Cardiologist – Heart and blood vessel specialist</b><br/>

<b>Dermatologist – Skin, hair, and nail specialist</b><br/>

<b>Neurologist – Brain and nervous system specialist</b><br/>

<b>Orthopedic Surgeon – Bone, joint, and muscle specialist</b><br/>

<b>Ophthalmologist – Eye and vision specialist</b><br/>

<b>Psychiatrist – Mental health and behavioral disorder specialist</b><br/>

<b>Oncologist – Cancer specialist</b><br/>

<b>Endocrinologist – Hormone and metabolism specialist</b><br/>

<b>Nephrologist – Kidney and urinary system specialist</b><br/>

<b>Gastroenterologist – Digestive system specialist</b><br/>


<b>Dr. A. Ramesh (Cardiologist)</b> <br/> Visiting Hours: 9:00 AM to 1:00 PM <br/> 3:00 PM to 8:00 PM. <br/><br/>

<b>Dr. S. Meena (Gynecologist)</b> <br/> Visiting Hours: 10:00 AM to 12:30 PM <br/> 4:00 PM to 7:30 PM. <br/><br/>

<b>Dr. K. Vijay Kumar (Orthopedic Surgeon)</b> <br/> Visiting Hours: 8:30 AM to 12:00 PM <br/> 5:00 PM to 9:00 PM. <br/><br/>

<b>Dr. P. Lakshmi (Pediatrician)</b> <br/> Visiting Hours: 9:30 AM to 1:30 PM <br/> 3:30 PM to 7:30 PM. <br/><br/>

<b>Dr. N. Anitha (Dermatologist)</b> <br/> Visiting Hours: 10:00 AM to 2:00 PM <br/> 4:00 PM to 8:00 PM. <br/><br/>

<b>Dr. R. Mahesh (Neurologist)</b> <br/> Visiting Hours: 9:00 AM to 12:30 PM <br/> 2:30 PM to 7:30 PM. <br/><br/>

<b>Dr. T. Deepa (Psychiatrist)</b> <br/> Visiting Hours: 10:30 AM to 1:30 PM <br/> 4:30 PM to 8:00 PM. <br/><br/>

""",
   "Visiting hours for Neurologist Dr. George are all days 5:00 pm to 8:00 pm.",
    "The Cardiologist Dr. Mehta is available from Monday to Saturday, 10:00 am to 1:00 pm.",
    "Dermatologist Dr. Priya consults patients every Tuesday and Thursday, 4:00 pm to 7:00 pm.",
    "Pediatrician Dr. Arjun is available daily from 9:00 am to 12:00 pm.",
    "Gynecologist Dr. Neeta has appointments on Monday, Wednesday, Friday, 2:00 pm to 5:00 pm.",
    "Orthopedic specialist Dr. Ramesh consults on Tuesday, Thursday, and Saturday, 6:00 pm to 9:00 pm.",
    "Dentist Dr. Anjali takes evening appointments from 5:30 pm to 8:30 pm, Monday to Saturday.",
    "General Physician Dr. Kumar is available daily from 8:00 am to 11:00 am.",
    "Psychiatrist Dr. Sonia consults on Monday to Friday, 3:00 pm to 6:00 pm.",
    "Ophthalmologist Dr. Raj is available from Tuesday to Saturday, 10:00 am to 1:00 pm.",
    "Urologist Dr. Harish sees patients on Monday, Wednesday, and Friday, 5:00 pm to 8:00 pm.",
    "ENT specialist Dr. Kavita has consulting hours daily from 9:30 am to 12:30 pm.",
    "Oncologist Dr. Vivek is available on Tuesday and Thursday, 2:00 pm to 6:00 pm.",
    "Endocrinologist Dr. Alok consults on Monday, Wednesday, and Friday, 4:00 pm to 7:00 pm.",
    "Gastroenterologist Dr. Shalini sees patients daily from 11:00 am to 2:00 pm.",
    "Physiotherapist Dr. Deepa is available Monday to Saturday, 8:00 am to 1:00 pm.",
    "Pulmonologist Dr. Suresh has appointments every Tuesday and Friday, 3:00 pm to 6:00 pm.",
    "Nephrologist Dr. Ajay consults on Monday to Saturday, 9:00 am to 12:00 pm.",
    "Rheumatologist Dr. Nisha is available Wednesday and Saturday, 2:00 pm to 5:00 pm.",
    "Dietitian Ms. Ritu consults Monday to Friday, 10:00 am to 1:00 pm.",
    "Surgeon Dr. Varun is available Tuesday and Thursday, 6:00 pm to 9:00 pm.",
    "Pathologist Dr. Shobha takes appointments daily from 8:00 am to 11:00 am.",
    "Radiologist Dr. Rohit is available Monday to Saturday, 12:00 pm to 3:00 pm.",
    "Chiropractor Dr. Sameer consults on Monday, Wednesday, and Friday, 5:00 pm to 8:00 pm.",
    "Homeopathy doctor Dr. Anita is available daily from 9:00 am to 12:00 pm.",
    "Ayurvedic doctor Dr. Manohar consults Tuesday to Saturday, 3:00 pm to 6:00 pm.",
    "Speech Therapist Ms. Geeta is available Monday to Friday, 2:00 pm to 5:00 pm.",
    "Occupational Therapist Mr. Karan consults Tuesday and Thursday, 10:00 am to 1:00 pm.",
    "Plastic Surgeon Dr. Sneha is available on Wednesday and Saturday, 4:00 pm to 7:00 pm.",
    "Immunologist Dr. Farhan consults Monday to Friday, 11:00 am to 2:00 pm.",
    "For anxiety at home, try slow breathing exercises, limit caffeine, and practice relaxation techniques. Journaling and regular physical activity can also help calm your mind.",
    "For constant stress, take short breaks, maintain a daily routine, and use relaxation methods like meditation or yoga. Talking to friends or a counselor may provide relief.",
    "To sleep better with racing thoughts, avoid screens before bed, keep a fixed sleep schedule, and try calming rituals like reading or herbal tea. Relaxation breathing helps reduce mind chatter.",
    "During panic attacks, focus on slow deep breathing and grounding exercises like naming objects around you. Remind yourself it will pass and seek medical help if frequent.",
    "To stop overthinking, practice mindfulness by focusing on the present moment. Limit worry time, write down thoughts, and engage in physical activities to distract your mind.",
    "If you feel sad all the time, talk openly with a trusted friend or counselor. Keep a routine, stay active, and do activities you enjoy. Seek professional support if sadness persists.",
    "To improve concentration, study in a quiet place, take regular breaks, and avoid multitasking. Meditation and focus exercises can gradually train your brain to stay attentive.",
    "When feeling lonely, try reaching out to friends, joining community groups, or volunteering. Engaging in hobbies can also create a sense of connection and purpose.",
    "To control anger quickly, take deep breaths, count to ten, and step away from the situation. Later, express feelings calmly and try relaxation practices to manage triggers.",
    "For depression relief, spend time in sunlight, exercise regularly, and eat balanced meals. Talking to supportive people and seeking therapy can provide long-term help.",
    "If you are unsure about needing therapy, consider if your emotions interfere with daily life. Persistent sadness, anxiety, or loss of interest are signs to seek professional help.",
    "When emotionally exhausted, prioritize rest, avoid overcommitment, and allow time for hobbies. Talking with loved ones can also help restore balance.",
    "To stop negative thoughts, challenge them by writing positive alternatives. Practice gratitude journaling and mindfulness meditation to reframe your mindset.",
    "Loss of interest may signal burnout or depression. Try re-engaging slowly with small enjoyable tasks and seek counseling if lack of interest continues.",
    "To stay calm before exams, prepare with a study schedule, practice mock tests, and use breathing techniques. Good sleep and balanced meals improve focus.",
    "For social anxiety, start with small group interactions, practice relaxation, and prepare simple conversation starters. Professional therapy may help with long-term management.",
    "If feeling lazy, set small achievable goals and reward yourself for completion. Regular exercise and structured routines can build motivation gradually.",
    "To deal with workplace stress, prioritize tasks, take short breaks, and set boundaries with workload. Talking to supervisors about challenges can also help.",
    "If you feel worthless, remind yourself of your strengths and past achievements. Talking with a counselor can help rebuild self-esteem and perspective.",
    "To reduce screen addiction, set time limits, use apps that track usage, and replace screen time with hobbies like reading, walking, or exercising.",
    "If you can’t control crying, allow yourself to release emotions safely. Talk with a trusted person, journal your feelings, and seek therapy if crying is frequent.",
    "For self-confidence, practice positive self-talk, improve body language, and celebrate small successes. Learning new skills boosts inner confidence over time.",
    "When feeling hopeless, remind yourself that tough times pass and seek support from close ones. Therapy, routine, and gratitude practices can restore hope.",
    "To manage fear of failure, reframe failure as learning, set realistic goals, and take small steps forward. Talking about fears reduces their intensity.",
    "If mentally tired, schedule rest periods, practice relaxation techniques, and cut down multitasking. Adequate sleep and healthy diet improve mental energy.",
    "For mood swings, maintain regular sleep, exercise, and avoid excessive caffeine or alcohol. Journaling feelings and stress management help stabilize emotions.",
    "When overwhelmed, break tasks into smaller steps and prioritize the most urgent. Practice deep breathing and give yourself permission to rest.",
    "To practice mindfulness, start with 5 minutes of focusing on breathing or sounds around you. Gradually increase practice and integrate it into daily tasks.",
    "If you feel isolated, reach out to support groups, join online communities, or reconnect with family. Volunteering also builds meaningful social bonds.",
    "To stay positive during tough times, practice gratitude, focus on what you can control, and surround yourself with supportive people. Small daily affirmations help uplift mood.",
 "For fever, you can take paracetamol 500mg every 6–8 hours as needed. Drink plenty of water, rest well, and monitor your temperature. If fever lasts more than 3 days, consult a doctor.",
    "For quick relief from headache, take paracetamol or ibuprofen. Stay hydrated and rest in a quiet dark room. If headaches are frequent, consult a physician for underlying causes.",
    "For stomach pain, you may take antacids or dicyclomine as advised. Avoid spicy food, oily items, and carbonated drinks. If pain is severe or persistent, seek medical help.",
    "To control high blood pressure, follow a low-salt diet and exercise daily. Medications like amlodipine or losartan may be prescribed by your doctor. Regular monitoring is very important.",
    "For cough, simple syrup with dextromethorphan may help. Drink warm water, ginger tea, and avoid cold items. If cough persists for more than 2 weeks, see a doctor.",
    "Chest pain should never be ignored. Immediately consult a doctor or go to emergency, especially if it is severe. It could be related to heart, lungs, or gastric issues.",
    "For throat infection, warm salt-water gargle and lozenges help. Antibiotics may be needed if it is bacterial, so consult a doctor. Drink warm fluids and avoid cold food.",
    "For vomiting, domperidone or ondansetron tablets may help. Stay hydrated with ORS or clear fluids. If vomiting continues or has blood, see a doctor urgently.",
    "Loose motion can be managed with ORS and plenty of fluids. Avoid oily and spicy food, eat light meals. If diarrhea lasts more than 2 days, consult a doctor.",
    "For allergy, antihistamines like cetirizine or loratadine are useful. Avoid known allergens like dust, pollen, or certain foods. If symptoms are severe, consult an allergist.",
    "For gas trouble, simethicone or antacids may help. Eat small meals and avoid carbonated drinks. Regular exercise also helps in digestion.",
    "For back pain, hot compress and paracetamol or ibuprofen may help. Gentle stretching can provide relief. If pain continues for weeks, consult a doctor.",
    "For acidity, antacids or proton pump inhibitors like omeprazole can help. Avoid spicy food, alcohol, and smoking. Eat smaller meals more often.",
    "For cold and running nose, antihistamines like cetirizine are useful. Steam inhalation gives quick relief. Rest and hydration are also important.",
    "For ear pain, paracetamol can reduce discomfort. Keep the ear dry and avoid inserting objects. If pain is severe, it may need antibiotics, so see a doctor.",
    "For sleeplessness, practice good sleep hygiene like fixed timings, no screen before bed. If needed, mild sleeping aids like melatonin may be prescribed. Avoid caffeine in evenings.",
    "To manage diabetes naturally, follow a strict diet with less sugar and carbs. Daily walking and yoga help in controlling sugar levels. Regular monitoring is a must.",
    "For tooth pain, paracetamol or ibuprofen gives relief. Salt-water gargle helps reduce infection. See a dentist for long-term solution like filling or root canal.",
    "For joint pain, painkillers like paracetamol or ibuprofen may help. Warm compress and light exercise reduce stiffness. If chronic, you may need specialist evaluation.",
    "Skin rashes can be managed with antihistamines and soothing creams. Avoid scratching and exposure to allergens. If rash spreads or has pus, consult a dermatologist.",
    "For migraine, paracetamol or sumatriptan tablets help in attacks. Avoid triggers like stress, loud noise, or certain foods. If frequent, preventive medication may be required.",
    "For constipation, take high-fiber diet, drink plenty of water. Mild laxatives like lactulose can be used if needed. Regular exercise improves bowel movement.",
    "For hair fall, a protein-rich diet and multivitamins help. Avoid stress and harsh chemicals on hair. If severe, consult a dermatologist for specific treatment.",
    "For eye redness, artificial tears or anti-allergic drops may help. Avoid rubbing the eyes and keep them clean. If pain or blurred vision occurs, consult an eye doctor.",
    "For anxiety, relaxation techniques and meditation are helpful. If needed, mild anxiolytic medicines may be prescribed by a psychiatrist. Avoid excess caffeine and improve sleep.",
    "For urinary infection, drink lots of water and cranberry juice. Antibiotics are usually needed, so consult a doctor. Burning sensation while urination must not be ignored.",
    "For throat dryness, sip warm water frequently and use lozenges. Avoid smoking or dry air exposure. If persistent, get a checkup to rule out other causes.",
    "For muscle pain, paracetamol or ibuprofen can be taken. Gentle stretching and warm compress reduce stiffness. Rest is also important for recovery.",
    "For dizziness, rest and hydration are first steps. Low blood pressure or ear issues may cause it. If frequent, consult a doctor for proper evaluation.",
    "To improve immunity, eat fruits, vegetables, and vitamin-C rich food. Regular exercise, proper sleep, and stress control are key. Avoid smoking and excess alcohol.",'I am a chatbot',
'I am doing well, thank you.',
'Do Exercise',
'Do Exercise',
'Do',
'Do',
'Regular exercise improves physical and mental health, boosts energy, and reduces the risk of chronic diseases.', 'A balanced workout routine includes cardio, strength training, flexibility exercises, and rest days.',  
'The best time to exercise depends on your personal preference and schedule, but consistency is key.',  
'To improve cardiovascular endurance, focus on activities like running, cycling, or swimming, gradually increasing intensity.',  
'Effective weight-loss exercises include running, HIIT, cycling, and bodyweight strength exercises.',  
'Building muscle requires progressive resistance training combined with adequate protein intake and recovery.',  
'Warming up increases blood flow to muscles and reduces the risk of injury during exercise.',  
'Aim to drink water before, during, and after exercise, typically 500ml every hour of activity.',  
'Post-workout recovery includes stretching, hydration, and consuming protein-rich meals or snacks.',  
'Stay motivated by setting achievable goals, tracking progress, and varying your workout routine.',  
'Beginner strength training exercises include squats, lunges, push-ups, and planks.',  
'Safely increase workout intensity by adding resistance, increasing duration, or incorporating intervals.',  
'Nutrition fuels workouts, aids recovery, and supports muscle growth and overall health.',  
'Signs of overtraining include fatigue, decreased performance, and prolonged muscle soreness.',  
'Improve flexibility with regular stretching exercises like yoga or dynamic warm-ups.',  
'Sleep aids muscle recovery, improves performance, and balances energy levels for exercise.',  
'Core-strengthening exercises include planks, sit-ups, and leg raises.',  
'Prevent injuries by using proper form, warming up, and avoiding overtraining.',  
'HIIT workouts boost calorie burn, improve endurance, and save time.',  
'Change your workout routine every 6-8 weeks to avoid plateaus and keep things challenging.',  
'Balance can be improved with exercises like single-leg stands, yoga poses, and balance boards.',  
'Incorporate fitness into your schedule by setting aside dedicated time and trying short workouts.',  
'Proper breathing enhances performance and ensures muscles receive enough oxygen.',  
'Measure progress by tracking strength gains, endurance improvements, and body composition changes.',  
'Fun activities to stay active include dancing, hiking, swimming, and group sports. <a href=\'http://www.youtube.com?q=fun\'',  
'मैं एक चैटबॉट हूँ',
'मैं अच्छा कर रहा हूँ, धन्यवाद।',
'व्यायाम करें',
'व्यायाम करें',
'करें',
'करें',
'नियमित व्यायाम शारीरिक और मानसिक स्वास्थ्य को बेहतर बनाता है, ऊर्जा को बढ़ाता है, और पुरानी बीमारियों के जोखिम को कम करता है।', 'एक संतुलित कसरत दिनचर्या में कार्डियो, शक्ति प्रशिक्षण, लचीलापन व्यायाम और आराम के दिन शामिल हैं।',
'व्यायाम करने का सबसे अच्छा समय आपकी व्यक्तिगत पसंद और शेड्यूल पर निर्भर करता है, लेकिन निरंतरता महत्वपूर्ण है।',
'हृदय संबंधी सहनशक्ति को बेहतर बनाने के लिए, धीरे-धीरे तीव्रता बढ़ाते हुए, दौड़ना, साइकिल चलाना या तैराकी जैसी गतिविधियों पर ध्यान केंद्रित करें।',
'प्रभावी वजन घटाने वाले व्यायामों में दौड़ना, HIIT, साइकिल चलाना और बॉडीवेट स्ट्रेंथ व्यायाम शामिल हैं।',
'मांसपेशियों के निर्माण के लिए पर्याप्त प्रोटीन सेवन और रिकवरी के साथ प्रगतिशील प्रतिरोध प्रशिक्षण की आवश्यकता होती है।',
'वार्म अप करने से मांसपेशियों में रक्त का प्रवाह बढ़ता है और व्यायाम के दौरान चोट लगने का जोखिम कम होता है।',
'व्यायाम से पहले, दौरान और बाद में पानी पीने का लक्ष्य रखें, आमतौर पर गतिविधि के हर घंटे में 500 मिली।', 'कसरत के बाद की रिकवरी में स्ट्रेचिंग, हाइड्रेशन और प्रोटीन युक्त भोजन या स्नैक्स का सेवन शामिल है।', 'प्राप्त करने योग्य लक्ष्य निर्धारित करके, प्रगति पर नज़र रखकर और अपने वर्कआउट रूटीन में बदलाव करके प्रेरित रहें।', 'शुरुआती शक्ति प्रशिक्षण अभ्यासों में स्क्वाट, लंज, पुश-अप और प्लैंक शामिल हैं।', 'प्रतिरोध जोड़कर, अवधि बढ़ाकर या अंतराल को शामिल करके सुरक्षित रूप से कसरत की तीव्रता बढ़ाएँ।', 'पोषण कसरत को बढ़ावा देता है, रिकवरी में सहायता करता है और मांसपेशियों की वृद्धि और समग्र स्वास्थ्य का समर्थन करता है।', 'ओवरट्रेनिंग के संकेतों में थकान, प्रदर्शन में कमी और लंबे समय तक मांसपेशियों में दर्द शामिल हैं।', 'योग या डायनेमिक वार्म-अप जैसे नियमित स्ट्रेचिंग व्यायामों से लचीलेपन में सुधार करें।', 'नींद मांसपेशियों की रिकवरी में सहायता करती है, प्रदर्शन में सुधार करती है और व्यायाम के लिए ऊर्जा के स्तर को संतुलित करती है।', 'कोर-मज़बूती वाले व्यायामों में प्लैंक, सिट-अप और लेग रेज शामिल हैं।', 'उचित फ़ॉर्म का उपयोग करके, वार्म-अप करके और बचने से चोटों को रोकें ओवरट्रेनिंग।',
'HIIT वर्कआउट कैलोरी बर्न को बढ़ाता है, सहनशक्ति में सुधार करता है और समय बचाता है।',
'स्थिरता से बचने और चीजों को चुनौतीपूर्ण बनाए रखने के लिए हर 6-8 सप्ताह में अपने वर्कआउट रूटीन को बदलें।',
'सिंगल-लेग स्टैंड, योगा पोज़ और बैलेंस बोर्ड जैसे व्यायामों से संतुलन में सुधार किया जा सकता है।',
'अपने शेड्यूल में फिटनेस को शामिल करें, इसके लिए समय निकालें और छोटे वर्कआउट आज़माएँ।',
'उचित साँस लेने से प्रदर्शन बढ़ता है और यह सुनिश्चित होता है कि मांसपेशियों को पर्याप्त ऑक्सीजन मिले।',
'ताकत में वृद्धि, सहनशक्ति में सुधार और शरीर की संरचना में बदलाव को ट्रैक करके प्रगति को मापें।',
'सक्रिय रहने के लिए मज़ेदार गतिविधियों में नृत्य, लंबी पैदल यात्रा, तैराकी और समूह खेल शामिल हैं। <a href=\'http://www.youtube.com?q=fun\'',
'நான் ஒரு சாட்போட்',
'நான் நன்றாக இருக்கிறேன், நன்றி.',
'உடற்பயிற்சி செய்',
'உடற்பயிற்சி செய்',
'செய்',
'செய்',
'வழக்கமான உடற்பயிற்சி உடல் மற்றும் மன ஆரோக்கியத்தை மேம்படுத்துகிறது, ஆற்றலை அதிகரிக்கிறது மற்றும் நாள்பட்ட நோய்களின் அபாயத்தைக் குறைக்கிறது.', 'ஒரு சீரான உடற்பயிற்சியில் கார்டியோ, வலிமை பயிற்சி, நெகிழ்வு பயிற்சிகள் மற்றும் ஓய்வு நாட்கள் ஆகியவை அடங்கும்.',
'உடற்பயிற்சி செய்வதற்கான சிறந்த நேரம் உங்கள் தனிப்பட்ட விருப்பம் மற்றும் அட்டவணையைப் பொறுத்தது, ஆனால் நிலைத்தன்மை முக்கியமானது.',
'இருதய சகிப்புத்தன்மையை மேம்படுத்த, ஓட்டம், சைக்கிள் ஓட்டுதல் அல்லது நீச்சல் போன்ற செயல்களில் கவனம் செலுத்துங்கள், படிப்படியாக தீவிரத்தை அதிகரிக்கும்.',
'பயனுள்ள எடை இழப்பு பயிற்சிகளில் ஓட்டம், HIIT, சைக்கிள் ஓட்டுதல் மற்றும் உடல் எடை வலிமை பயிற்சிகள் ஆகியவை அடங்கும்.',
'தசையை உருவாக்குவதற்கு போதுமான புரத உட்கொள்ளல் மற்றும் மீட்புடன் இணைந்து முற்போக்கான எதிர்ப்பு பயிற்சி தேவைப்படுகிறது.',
'வெப்பமயமாதல் தசைகளுக்கு இரத்த ஓட்டத்தை அதிகரிக்கிறது மற்றும் உடற்பயிற்சியின் போது காயம் ஏற்படும் அபாயத்தை குறைக்கிறது.',
'உடற்பயிற்சிக்கு முன்பும், உடற்பயிற்சியின் போதும், பின்பும், பொதுவாக ஒவ்வொரு மணிநேரமும் 500மிலி தண்ணீர் குடிக்க வேண்டும்.',
'வொர்க்அவுட்டிற்குப் பிந்தைய மீட்பு, நீட்டுதல், நீரேற்றம் மற்றும் புரதம் நிறைந்த உணவு அல்லது சிற்றுண்டிகளை உட்கொள்வது ஆகியவை அடங்கும்.',
'அடையக்கூடிய இலக்குகளை அமைப்பதன் மூலமும், முன்னேற்றத்தைக் கண்காணிப்பதன் மூலமும், உங்கள் வொர்க்அவுட்டை மாற்றுவதன் மூலமும் உந்துதலாக இருங்கள்.',
'தொடக்க வலிமை பயிற்சி பயிற்சிகளில் குந்துகைகள், நுரையீரல்கள், புஷ்-அப்கள் மற்றும் பலகைகள் ஆகியவை அடங்கும்.',
'எதிர்ப்பைச் சேர்ப்பதன் மூலம், கால அளவை அதிகரிப்பதன் மூலம் அல்லது இடைவெளிகளைச் சேர்ப்பதன் மூலம் உடற்பயிற்சியின் தீவிரத்தை பாதுகாப்பாக அதிகரிக்கவும்.',
'ஊட்டச்சத்து உடற்பயிற்சிகளுக்கு எரிபொருள் அளிக்கிறது, மீட்புக்கு உதவுகிறது மற்றும் தசை வளர்ச்சி மற்றும் ஒட்டுமொத்த ஆரோக்கியத்தை ஆதரிக்கிறது.',
'அதிகப் பயிற்சியின் அறிகுறிகள் சோர்வு, செயல்திறன் குறைதல் மற்றும் நீடித்த தசை வலி ஆகியவை அடங்கும்.',
'யோகா அல்லது டைனமிக் வார்ம்-அப்கள் போன்ற வழக்கமான நீட்சி பயிற்சிகள் மூலம் நெகிழ்வுத்தன்மையை மேம்படுத்தவும்.',
'தூக்கம் தசை மீட்புக்கு உதவுகிறது, செயல்திறனை மேம்படுத்துகிறது மற்றும் உடற்பயிற்சிக்கான ஆற்றல் அளவை சமன் செய்கிறது.',
'கருவை வலுப்படுத்தும் பயிற்சிகளில் பலகைகள், சிட்-அப்கள் மற்றும் கால்களை உயர்த்துதல் ஆகியவை அடங்கும்.',
'சரியான வடிவத்தைப் பயன்படுத்துவதன் மூலம் காயங்களைத் தடுக்கவும், வெப்பமடைதல் மற்றும் அதிகப்படியான பயிற்சியைத் தவிர்ப்பது.',
'HIIT உடற்பயிற்சிகள் கலோரிகளை எரிப்பதை அதிகரிக்கின்றன, சகிப்புத்தன்மையை மேம்படுத்துகின்றன மற்றும் நேரத்தை மிச்சப்படுத்துகின்றன.',
'பீடபூமிகளைத் தவிர்க்கவும் விஷயங்களைச் சவாலாக வைத்திருக்கவும் ஒவ்வொரு 6-8 வாரங்களுக்கு ஒருமுறை உங்கள் வொர்க்அவுட்டை மாற்றவும்.',
'சிங்கிள்-லெக் ஸ்டாண்டுகள், யோகா போஸ்கள் மற்றும் பேலன்ஸ் போர்டு போன்ற பயிற்சிகள் மூலம் சமநிலையை மேம்படுத்தலாம்.',
'அர்ப்பணிப்பு நேரத்தை ஒதுக்கி, குறுகிய உடற்பயிற்சிகளை முயற்சிப்பதன் மூலம் உங்கள் அட்டவணையில் உடற்தகுதியை இணைத்துக் கொள்ளுங்கள்.',
'சரியான சுவாசம் செயல்திறனை அதிகரிக்கிறது மற்றும் தசைகள் போதுமான ஆக்ஸிஜனைப் பெறுவதை உறுதி செய்கிறது.',
'வலிமை ஆதாயங்கள், சகிப்புத்தன்மை மேம்பாடுகள் மற்றும் உடல் அமைப்பு மாற்றங்கள் ஆகியவற்றைக் கண்காணிப்பதன் மூலம் முன்னேற்றத்தை அளவிடவும்.',
'சுறுசுறுப்பாக இருக்க சில வேடிக்கையான நடவடிக்கைகள் என்ன. நடனம், நடைபயணம், நீச்சல் மற்றும் குழு விளையாட்டு ஆகியவை சுறுசுறுப்பாக இருக்க வேடிக்கையான செயல்பாடுகள். <a href=\'http://www.youtube.com?q=fun\''
]
def preprocess_text(text, stopwords=[]):
    # Remove punctuation, lowercase, remove stopwords
    stopwords_set = set(stopwords)
    words = re.sub(r"[^\w\s]", "", text).lower().split()
    filtered_words = [word for word in words if word not in stopwords_set]
    return " ".join(filtered_words)
    
    
def get_response(msg):

    msg = msg.lower()


    #else:
    #return {"type": "text", "data": "Try asking about GPT tools, AI videos, or language learning."}
    # -------- TEXT RESPONSES FROM DICTIONARY --------
    
    """
    if "gpt" in msg:
        return {"type": "links", "data": learning_resources["gpt"]}

    elif "ai video" in msg:
        return {"type": "links", "data": learning_resources["ai videos"]}

    elif "language" in msg:
        return {"type": "links", "data": learning_resources["language tutor"]}
    
    elif "hello" in msg or "hi" in msg:
        return {"type": "text", "data": "Hello! Ask me about GPT tools, AI videos, or language tutors."}
    """
    for key in learning_resources:
        if key in msg:  # check if the key is mentioned in the message
            return {"type": "links", "data": learning_resources[key]}
    for key in learning_resources2:
        if key in msg:  # check if the key is mentioned in the message
            return {"type": "text", "data": learning_resources2[key]}
                      
            
    # -------- DEFAULT RESPONSE --------
    for question in responses:
        
        q = question.lower().replace(":", "").replace("?", "")
     
        if q in msg or any(word in msg for word in q.split()):

          reply = random.choice(responses[question])

          return {"type": "text", "data": reply}
    """
    # -------- COSINE SIMILARITY WITH QUERIES --------
    stopwords = ["what", "and", "is", "are", "the", "of", "to", "a", "how", "can"]
    processed_queries = [preprocess_text(q, stopwords) for q in queriesnew]
    processed_input = preprocess_text(msg, stopwords)
    
    all_texts = processed_queries + [processed_input]
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(all_texts)
    
    similarity_scores = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])
    most_similar_index = similarity_scores.argmax()
    
    # Retrieve the response
    response = responsesnew[most_similar_index]
    
    return {"type": "text", "data": response}
    """
    return {"type": "text", "data": random.choice(responses["default"])}

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    user_msg = request.json["message"]

    response = get_response(user_msg)

    return jsonify(response)


if __name__ == "__main__":
    app.run(debug=True)
