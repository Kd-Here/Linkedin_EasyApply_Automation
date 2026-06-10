

###################################################### APPLICATION INPUTS ######################################################


# >>>>>>>>>>> Easy Apply Questions & Inputs <<<<<<<<<<<

# Give an relative path of your default resume to be uploaded. If file in not found, will continue using your previously uploaded resume in LinkedIn.
default_resume_path = "all resumes/default/resume.pdf"      # (In Development)

# What do you want to answer for questions that ask about years of experience you have, this is different from current_experience? 
years_of_experience = "3"          # A number in quotes Eg: "0","1","2","3","4", etc.

# Do you need visa sponsorship now or in future?
require_visa = "No"               # "Yes" or "No"

# What is the link to your portfolio website, leave it empty as "", if you want to leave this question unanswered
website = "https://kd-here.github.io/"                        # "www.example.bio" or "" and so on....

# Please provide the link to your LinkedIn profile.
linkedIn = "https://www.linkedin.com/in/kunal-dongre-167b6b20b/"       # "https://www.linkedin.com/in/example" or "" and so on...

# What is the status of your citizenship? # If left empty as "", tool will not answer the question. However, note that some companies make it compulsory to be answered
# Valid options are: "U.S. Citizen/Permanent Resident", "Non-citizen allowed to work for any employer", "Non-citizen allowed to work for current employer", "Non-citizen seeking work authorization", "Canadian Citizen/Permanent Resident" or "Other"
us_citizenship = "Other"



## SOME ANNOYING QUESTIONS BY COMPANIES 🫠 ##

# What to enter in your desired salary question (American and European), What is your expected CTC (South Asian and others)?, only enter in numbers as some companies only allow numbers,
desired_salary = 1200000          # 80000, 90000, 100000 or 120000 and so on... Do NOT use quotes
'''
Note: If question has the word "lakhs" in it (Example: What is your expected CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
And if asked in months, then it will divide by 12 and answer. Examples:
* 2400000 will be answered as "200000"
* 850000 will be answered as "70833"
'''

# What is your current CTC? Some companies make it compulsory to be answered in numbers...
current_ctc = 800000            # 800000, 900000, 1000000 or 1200000 and so on... Do NOT use quotes
'''
Note: If question has the word "lakhs" in it (Example: What is your current CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
# And if asked in months, then it will divide by 12 and answer. Examples:
# * 2400000 will be answered as "200000"
# * 850000 will be answered as "70833"
'''

# (In Development) # Currency of salaries you mentioned. Companies that allow string inputs will add this tag to the end of numbers. Eg: 
# currency = "INR"                 # "USD", "INR", "EUR", etc.

# What is your notice period in days?
notice_period = 0                   # Any number >= 0 without quotes. Eg: 0, 7, 15, 30, 45, etc.
'''
Note: If question has 'month' or 'week' in it (Example: What is your notice period in months), 
then it will divide by 30 or 7 and answer respectively. Examples:
* For notice_period = 66:
  - "66" OR "2" if asked in months OR "9" if asked in weeks
* For notice_period = 15:"
  - "15" OR "0" if asked in months OR "2" if asked in weeks
* For notice_period = 0:
  - "0" OR "0" if asked in months OR "0" if asked in weeks
'''

# Your LinkedIn headline in quotes Eg: "Software Engineer @ Google, Masters in Computer Science", "Recent Grad Student @ MIT, Computer Science"
linkedin_headline = f"AI Engineer | Ex - Jio | Python, FastAPI, LLMs, RAG, AI Agents, LangChain, Computer Vision | Immediate Joiner" # "Headline" or "" to leave this question unanswered

# Your summary in quotes, use \n to add line breaks if using single quotes "Summary".You can skip \n if using triple quotes """Summary"""
linkedin_summary = """
My journey into Data Science began with a burning desire to unlock hidden patterns and extract meaningful insights from complex datasets. I thrive on the challenge of applying advanced analytics techniques to solve real-world problems and make informed decisions.

In addition to my technical expertise, I have developed strong communication skills through my experience as an ML blogger. I am an avid storyteller, passionate about translating complex concepts into accessible and engaging content. Through my blog, I aim to inspire and educate others about the fascinating world of machine learning, igniting their curiosity and fostering a community of knowledge sharing.

If you share the same passion for data-driven insights and are looking for a driven and dynamic individual to join your team or collaborate on exciting projects, let's connect! Together, we can unlock the true power of data and drive transformative change.

"""

'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Your cover letter in quotes, use \n to add line breaks if using single quotes "Cover Letter".You can skip \n if using triple quotes """Cover Letter""" (This question makes sense though)
cover_letter = """
I am writing to express my interest in the AI/ML position at your organization.

I have a strong interest in machine learning and artificial intelligence, supported by hands-on learning and a solid technical foundation. To further strengthen my expertise, I took a planned six-month learning sabbatical focused on developing a deeper understanding of machine learning concepts, deep learning architectures, and the mathematics that underpin modern AI systems.

During this period, I studied neural networks, optimization techniques, and model training from first principles. This experience allowed me to move beyond viewing neural networks as black-box models and develop a deeper understanding of how they learn representations and generate predictions. To validate my theoretical knowledge, I also appeared for and qualified the GATE examination.

I am particularly excited about opportunities where I can apply both my analytical skills and growing expertise in AI/ML to solve real-world problems. I enjoy learning complex concepts, working with data-driven systems, and continuously improving my technical capabilities.

I would welcome the opportunity to discuss how my background, technical skills, and enthusiasm for machine learning can contribute to your team. Thank you for your time and consideration.
"""
##> ------ Dheeraj Deshwal : dheeraj9811 Email:dheeraj20194@iiitd.ac.in/dheerajdeshwal9811@gmail.com - Feature ------

# Your user_information_all letter in quotes, use \n to add line breaks if using single quotes "user_information_all".You can skip \n if using triple quotes """user_information_all""" (This question makes sense though)
# We use this to pass to AI to generate answer from information , Assuing Information contians eg: resume  all the information like name, experience, skills, Country, any illness etc. 
user_information_all ="""
9987572499
Name: KUNAL DONGRE
Last Role: Gen AI & ML Engineer
Emailid : vithaldev33@gmail.com

WORK EXPERIENCES
1] AI Engineer
Reliance Jio
Nov 2024 - Oct 2025
Transitioned to AI Engineering by integrating LLMs, RAG-based semantic retrieval, and conversational AI into
infrastructure operations and ticketing support systems.
Enhanced contextual understanding of infrastructure incidents by resolving inconsistencies in ticket descriptions (e.g., firewall
port failures, TCP connectivity errors, access-rule related incidents), improving accuracy during investigations.
Increased efficiency of incident investigations by surfacing relevant historical resolutions and related infrastructure events,
significantly reducing manual knowledge discovery during troubleshooting.
Achieved a 30-40% reduction in manual ticket search effort.
Technologies / Skills Used : LLMs, RAG, AI, Chormadb, LangChain, Ollama

2] AIOps Engineer
Reliance Jio
Sep 2023 - Oct 2024

Worked on infrastructure automation for enterprise network operations within CloudXP, focusing on firewall, DNS, load
balancer, observability, and ticket management systems.
Developed monitoring and alert-handling for system failure detection, and built backend APIs and operational tooling for
Cisco ASA Firewalls, F5 Load Balancers, and Cisco Nexus network infrastructure.
Analyzed operational support tickets and identified limitations in traditional rule-based automation approaches due to
inconsistent ticket structures and unstructured issue descriptions across enterprise network operations.
Technologies / Skills Used : Cisco ASA, F5 Load Balancers, Cisco Nexus, Python, React, SQL, Flask

3] ML Engineer
May 2022 - Jun 2023
IIT Madras Research Park
Built a modular autonomous perception pipeline capable of real-time road scene understanding.
Simulated core components of self-driving systems including object detection, classification, segmentation, and lane
tracking.
Published a technical white paper documenting the system architecture, perception workflow, and implementation approach
for autonomous driving simulation environments.
Technologies / Skills Used : Pytorch, Tensorflow, Yolo, Audacity, CARLA, Autonomous Perception, Segmentation


PERSONAL PROJECTS NAME: Autonomous Job Hunt Agent Github
Developed a multi-agent AI system leveraging LLMs, RAG, browser automation, and workflow orchestration to automate
end-to-end job search activities.
The platform integrates job discovery, profile matching, resume optimization, application tracking, and interview preparation
into a unified workflow.
Technologies / Tools Used : Python, FastAPI, React, Chromadb, Docker, Ollama, n8n


SKILLS
Programming Languages : Python, C, JavaScript, SQL
Frameworks & Libraries : FastAPI, LangChain, Django, Node.js, React, Flask, Keras, Tensorflow, Pytorch
Databases : Vector DB, MySQL, SQLite, Firebase
Soft Skills : Critical Thinking, Time Management, Decision Making
Tools & Platforms : Docker, OpenAI API, GitHub, Postman, Chromadb

EDUCATION: Terna Engineering College Mumbai 
B.Tech CSE  2019 - 2023  CGPA : 8.6

ACHIVEMENTS
Qualified GATE Data Science & AI exam among 100000+ candidates nationwide (03/2026) with AIR 4561 in: Data Science
& Artificial Intelligence. """
##<
'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Name of your most recent employer
recent_employer = "Jio Platforms Limited" # "", "Lala Company", "Google", "Snowflake", "Databricks"

# Example question: "On a scale of 1-10 how much experience do you have building web or mobile applications? 1 being very little or only in school, 10 being that you have built and launched applications to real users"
confidence_level = "8"             # Any number between "1" to "10" including 1 and 10, put it in quotes ""
##



# >>>>>>>>>>> RELATED SETTINGS <<<<<<<<<<<

## Allow Manual Inputs
# Should the tool pause before every submit application during easy apply to let you check the information?
pause_before_submit = True      # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''

# Should the tool pause if it needs help in answering questions during easy apply?
# Note: If set as False will answer randomly...
pause_at_failed_question = True    # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''
##

# Do you want to overwrite previous answers?
overwrite_previous_answers = False # True or False, Note: True or False are case-sensitive





