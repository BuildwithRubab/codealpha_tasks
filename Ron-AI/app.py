
import streamlit as st
import random
import re
import html

st.set_page_config(
    page_title="Ron AI",
    page_icon="🤖",
    layout="wide"
)

# -------------------- STYLING --------------------

st.markdown("""
<style>
.stApp {
    background: #10101e;
    color: #f5f5ff;
}

.block-container {
    max-width: 900px;
    padding-top: 1.5rem;
    padding-bottom: 100px;
}

.hero {
    padding: 22px;
    border-radius: 22px;
    background: linear-gradient(135deg, #7044d8, #34205f);
    border: 1px solid #55418c;
    margin-bottom: 22px;
}

.hero h1 {
    color: white;
    font-size: 36px;
    margin: 0;
}

.hero p {
    color: #e0d8ff;
    margin: 5px 0 0 0;
}

.chat-row {
    display: flex;
    width: 100%;
    margin: 12px 0;
}

.chat-row.user {
    justify-content: flex-end;
}

.chat-row.assistant {
    justify-content: flex-start;
}

.chat-bubble {
    max-width: 75%;
    padding: 12px 17px;
    border-radius: 20px;
    font-size: 15px;
    line-height: 1.6;
    overflow-wrap: anywhere;
    white-space: pre-wrap;
}

.user-bubble {
    background: linear-gradient(135deg, #8055e8, #6035c6);
    color: white;
    border-bottom-right-radius: 5px;
}

.assistant-bubble {
    background: #25253a;
    color: #f2f0ff;
    border: 1px solid #363650;
    border-bottom-left-radius: 5px;
}

div[data-testid="stChatInput"] {
    background: #19192c;
    border: 1px solid #454064;
    border-radius: 25px;
    padding: 5px 12px;
}

div[data-testid="stChatInput"] textarea {
    color: white;
}

div[data-testid="stChatInput"] textarea::placeholder {
    color: #aaa8c5;
}

div[data-testid="stChatInput"] button {
    background: #7048d9;
    border-radius: 50%;
}

div[data-testid="stChatInput"] button:hover {
    background: #8b68f0;
}

.stButton > button {
    background: #28213f;
    color: white;
    border: 1px solid #494066;
    border-radius: 12px;
}

.stButton > button:hover {
    background: #493478;
    color: white;
    border-color: #8d72df;
}

[data-testid="stSidebar"] {
    background: #171729;
}
</style>
""", unsafe_allow_html=True)

# -------------------- FAQ DATABASE --------------------
# Keep adding questions here using the same format:
# ("Category", ["keyword1", "keyword2"], "Answer")

faqs = [

# AI / TECHNOLOGY
("AI / Technology", ["artificial intelligence", "what is ai", "define ai"],
 "Artificial Intelligence (AI) enables machines to perform tasks that normally require human intelligence, such as learning, reasoning, and problem-solving."),

("AI / Technology", ["machine learning", "what is ml"],
 "Machine Learning is a part of AI that allows computers to learn patterns from data and make predictions."),

("AI / Technology", ["deep learning"],
 "Deep Learning uses multi-layered neural networks to learn complex patterns from data."),

("AI / Technology", ["generative ai"],
 "Generative AI creates new content such as text, images, audio, video, or code."),

("AI / Technology", ["large language model", "what is llm"],
 "A Large Language Model (LLM) is an AI model trained on large amounts of text to understand and generate language."),

("AI / Technology", ["chatgpt", "what is chat gpt"],
 "ChatGPT is an AI assistant that can answer questions, explain concepts, help with writing, coding, and brainstorming."),

("AI / Technology", ["neural network"],
 "A neural network is a computing model inspired by the human brain. It learns patterns from data."),

("AI / Technology", ["prompt engineering"],
 "Prompt Engineering is the process of writing clear instructions to guide an AI model toward useful responses."),

("AI / Technology", ["robotics"],
 "Robotics is the field of designing, building, and programming robots."),

("AI / Technology", ["computer vision"],
 "Computer Vision enables computers to interpret images and videos."),

("AI / Technology", ["natural language processing", "what is nlp"],
 "Natural Language Processing helps computers understand and generate human language."),

("AI / Technology", ["internet of things", "what is iot"],
 "The Internet of Things connects physical devices to the internet so they can collect and exchange data."),

("AI / Technology", ["cloud computing"],
 "Cloud Computing provides services such as storage, servers, and databases over the internet."),

("AI / Technology", ["blockchain"],
 "Blockchain is a distributed digital ledger that records transactions in linked blocks."),

("AI / Technology", ["cybersecurity"],
 "Cybersecurity protects computers, networks, applications, and data from digital attacks."),

# PROGRAMMING
("Programming", ["python"],
 "Python is a high-level programming language known for its simple syntax. It is used in AI, web development, automation, and data science."),

("Programming", ["java"],
 "Java is an object-oriented programming language used in enterprise software, Android development, and backend applications."),

("Programming", ["c programming", "what is c language"],
 "C is a procedural programming language used in operating systems, embedded systems, and low-level programming."),

("Programming", ["c++", "cpp"],
 "C++ supports procedural, object-oriented, and generic programming."),

("Programming", ["javascript"],
 "JavaScript makes websites interactive and can also be used for backend development."),

("Programming", ["html"],
 "HTML stands for HyperText Markup Language. It defines the structure of web pages."),

("Programming", ["css"],
 "CSS stands for Cascading Style Sheets. It controls the appearance and layout of web pages."),

("Programming", ["variable"],
 "A variable is a named storage location used to hold a value in a program."),

("Programming", ["data type"],
 "A data type specifies the kind of value a variable can store, such as integer, float, string, or boolean."),

("Programming", ["loop", "what is looping"],
 "A loop repeats a block of code while a condition is true or for a specified number of iterations."),

("Programming", ["function"],
 "A function is a reusable block of code that performs a particular task."),

("Programming", ["array"],
 "An array is a collection of elements stored under one name, usually accessed using an index."),

("Programming", ["list in python", "python list"],
 "A Python list is an ordered, mutable collection that can store multiple values."),

("Programming", ["dictionary in python", "python dictionary"],
 "A Python dictionary stores data in key-value pairs using curly braces."),

("Programming", ["recursion"],
 "Recursion is a technique in which a function calls itself to solve smaller versions of a problem."),

("Programming", ["compiler"],
 "A compiler translates source code into machine code or another target form before execution."),

("Programming", ["interpreter"],
 "An interpreter executes program instructions, often one statement at a time."),

("Programming", ["syntax error"],
 "A syntax error occurs when code violates the grammar rules of a programming language."),

("Programming", ["debugging"],
 "Debugging is the process of finding and fixing errors in a program."),

("Programming", ["algorithm"],
 "An algorithm is a finite sequence of clear steps used to solve a problem."),

("Programming", ["what is a program"],
 "A program is a set of instructions written to make a computer perform a task."),

# COMPUTER SCIENCE
("Computer Science", ["data structure"],
 "A data structure is a way of organizing and storing data so it can be accessed and modified efficiently."),

("Computer Science", ["stack"],
 "A stack is a linear data structure that follows LIFO: Last In, First Out."),

("Computer Science", ["queue"],
 "A queue is a linear data structure that follows FIFO: First In, First Out."),

("Computer Science", ["linked list"],
 "A linked list is made of nodes, where each node stores data and a link to another node."),

("Computer Science", ["binary search"],
 "Binary Search finds an element in a sorted list by repeatedly dividing the search range in half."),

("Computer Science", ["sorting"],
 "Sorting arranges data in a particular order, such as ascending or descending."),

("Computer Science", ["database"],
 "A database is an organized collection of data that can be stored, accessed, managed, and updated."),

("Computer Science", ["dbms"],
 "A DBMS is software used to create, manage, and interact with databases."),

("Computer Science", ["operating system"],
 "An Operating System manages computer hardware and software resources."),

("Computer Science", ["ram"],
 "RAM stands for Random Access Memory. It temporarily stores data and instructions currently being used."),

("Computer Science", ["rom"],
 "ROM stands for Read-Only Memory. It retains data even when power is switched off."),

("Computer Science", ["cpu"],
 "The CPU, or Central Processing Unit, executes instructions and performs calculations."),

("Computer Science", ["computer network"],
 "A computer network is a group of connected devices that communicate and share resources."),

("Computer Science", ["ip address"],
 "An IP address is a numerical address used to identify a device on a network."),

("Computer Science", ["software"],
 "Software is a set of programs and instructions that tell a computer how to perform tasks."),

("Computer Science", ["hardware"],
 "Hardware refers to the physical components of a computer, such as the keyboard, monitor, and motherboard."),

("Computer Science", ["bfs"],
 "Breadth-First Search explores a graph level by level, commonly using a queue."),

("Computer Science", ["dfs"],
 "Depth-First Search explores a path as deeply as possible before backtracking."),

("Computer Science", ["binary tree"],
 "A binary tree is a tree data structure in which each node has at most two children."),

("Computer Science", ["object oriented programming", "oops"],
 "Object-Oriented Programming organizes code using objects and classes. Its main concepts include encapsulation, inheritance, polymorphism, and abstraction."),

# PROJECTS / DEVELOPMENT
("Projects / Development", ["streamlit"],
 "Streamlit is a Python framework for creating interactive web apps quickly."),

("Projects / Development", ["github"],
 "GitHub is an online platform for hosting Git repositories and collaborating on code."),

("Projects / Development", ["git"],
 "Git is a version control system that tracks changes in files and helps developers collaborate."),

("Projects / Development", ["api"],
 "An API allows different software applications to communicate with each other."),

("Projects / Development", ["website"],
 "A website is a collection of related web pages accessed through a web browser."),

("Projects / Development", ["frontend"],
 "Frontend development focuses on the part of an application that users see and interact with."),

("Projects / Development", ["backend"],
 "Backend development handles server-side logic, databases, authentication, and processing."),

("Projects / Development", ["full stack"],
 "Full-stack development involves working on both frontend and backend parts of an application."),

("Projects / Development", ["hackathon"],
 "A hackathon is an event where participants build projects or prototypes within a limited time."),

("Projects / Development", ["how to make a chatbot"],
 "You can build a basic chatbot using Python, a collection of questions and answers, and a matching method."),

("Projects / Development", ["how to make a website"],
 "You can start with HTML for structure, CSS for styling, and JavaScript for interactivity."),

# STUDY / COLLEGE
("Study / College", ["study tips", "how to study"],
 "Study in focused sessions, keep your phone away, test yourself with questions, and revise regularly."),

("Study / College", ["concentration", "focus while studying"],
 "Try a 25-minute study session, remove distractions, set one small target, and take a short break afterward."),

("Study / College", ["exam preparation", "prepare for exams"],
 "Make a topic list, prioritize important concepts, practice previous questions, and revise actively."),

("Study / College", ["time management"],
 "Time management means planning how to use your time effectively. Prioritize tasks and divide large tasks into smaller steps."),

("Study / College", ["engineering student"],
 "Engineering students benefit from strengthening fundamentals, practicing problem-solving, building projects, and learning teamwork."),

("Study / College", ["group study"],
 "Group study can help students discuss difficult concepts, explain topics, and solve problems together."),

("Study / College", ["how to improve memory"],
 "Use active recall, spaced repetition, practice questions, and adequate sleep to help retain information."),

# CAREER / JOBS
("Career / Jobs", ["internship"],
 "An internship provides practical experience in a field. Look for relevant work, mentorship, and clear learning outcomes."),

("Career / Jobs", ["resume", "cv"],
 "A resume is a concise document describing your education, skills, projects, experience, and achievements."),

("Career / Jobs", ["linkedin"],
 "LinkedIn is a professional networking platform used to showcase skills, connect with people, and discover opportunities."),

("Career / Jobs", ["software engineer"],
 "A Software Engineer designs, develops, tests, and maintains software systems."),

("Career / Jobs", ["ai engineer"],
 "An AI Engineer develops applications and systems that use artificial intelligence and machine learning."),

("Career / Jobs", ["data scientist"],
 "A Data Scientist analyzes data using statistics, programming, and machine learning."),

("Career / Jobs", ["interview"],
 "An interview evaluates a candidate's skills, experience, communication, and suitability for a role."),

("Career / Jobs", ["skills for cse students"],
 "Important skills include programming, data structures, problem-solving, databases, communication, teamwork, and project development."),

# SCIENCE
("Science", ["photosynthesis"],
 "Photosynthesis is the process by which green plants use sunlight, water, and carbon dioxide to produce glucose and oxygen."),

("Science", ["gravity"],
 "Gravity is the force of attraction between objects with mass."),

("Science", ["solar system"],
 "The Solar System consists of the Sun and objects that orbit it, including planets, moons, asteroids, and comets."),

("Science", ["black hole"],
 "A black hole is a region of space where gravity is so strong that nothing can escape beyond its event horizon."),

("Science", ["water formula"],
 "The chemical formula of water is H₂O. Each molecule contains two hydrogen atoms and one oxygen atom."),

("Science", ["speed of light"],
 "The speed of light in a vacuum is approximately 299,792,458 metres per second."),

("Science", ["human heart"],
 "The human heart is a muscular organ that pumps blood throughout the body."),

("Science", ["dna"],
 "DNA stands for Deoxyribonucleic Acid. It carries genetic information in living organisms."),

# GEOGRAPHY / GK
("Geography / GK", ["capital of india", "india capital"],
 "The capital of India is New Delhi."),

("Geography / GK", ["prime minister of india", "who is the pm of india"],
 "The Prime Minister is the head of the government of India. Check a current source for the latest officeholder."),

("Geography / GK", ["largest country"],
 "Russia is the largest country in the world by land area."),

("Geography / GK", ["smallest country"],
 "Vatican City is the smallest independent country in the world by area."),

("Geography / GK", ["longest river"],
 "The Nile is traditionally described as the world's longest river, although some measurements argue for the Amazon."),

("Geography / GK", ["highest mountain"],
 "Mount Everest is the highest mountain above sea level."),

("Geography / GK", ["continents"],
 "The commonly taught model has seven continents: Asia, Africa, North America, South America, Antarctica, Europe, and Australia."),

("Geography / GK", ["oceans"],
 "The five commonly recognized oceans are the Pacific, Atlantic, Indian, Southern, and Arctic Oceans."),

("Geography / GK", ["national animal of india"],
 "The national animal of India is the Bengal tiger."),

("Geography / GK", ["national bird of india"],
 "The national bird of India is the Indian peacock."),

# HISTORY / INVENTIONS
("History / Inventions", ["who invented telephone"],
 "Alexander Graham Bell is widely credited with inventing and patenting the telephone."),

("History / Inventions", ["who invented computer"],
 "There is no single inventor of the modern computer. Charles Babbage designed the Analytical Engine, an important early concept."),

("History / Inventions", ["who invented internet"],
 "The internet developed through the work of many researchers. Vint Cerf and Bob Kahn helped develop TCP/IP."),

("History / Inventions", ["first person on moon"],
 "Neil Armstrong was the first person to walk on the Moon, during Apollo 11 in 1969."),

("History / Inventions", ["independence of india"],
 "India became independent from British rule on 15 August 1947."),

("History / Inventions", ["taj mahal"],
 "The Taj Mahal is a marble mausoleum in Agra, built by Mughal emperor Shah Jahan in memory of Mumtaz Mahal."),

# CREATIVE QUESTIONS
("Creative Questions", ["tell me a joke", "joke"],
 "Why did the computer go to the doctor? Because it had a virus!"),

("Creative Questions", ["inspire me", "motivate me"],
 "You don't need to be perfect to begin. Start with one small step, and let consistency build your progress."),

("Creative Questions", ["give me an idea"],
 "Try building a student productivity app that helps users organize tasks, deadlines, and study sessions."),

("Creative Questions", ["write a poem"],
 "Small steps beneath the sky,\nDreams grow as the days pass by.\nKeep your courage, keep your light,\nEvery effort makes you bright."),

("Creative Questions", ["what if ai"],
 "AI could change how people learn, work, create, and solve problems. Its impact depends on how responsibly it is developed and used."),

# RIDDLES
("Riddles", ["riddle", "give me a riddle"],
 "Here's one: What has keys but cannot open locks?"),

("Riddles", ["answer to riddle", "what is the answer"],
 "The answer to the keys riddle is a piano."),

("Riddles", ["what has hands but cannot clap"],
 "A clock has hands but cannot clap."),

("Riddles", ["what gets wetter as it dries"],
 "A towel gets wetter as it dries something."),

("Riddles", ["what has a neck but no head"],
 "A bottle has a neck but no head."),

# EVERYDAY QUESTIONS
("Everyday Questions", ["what is your name"],
 "I'm Ron AI, your FAQ chatbot!"),

("Everyday Questions", ["how are you"],
 "I'm doing great and ready to answer your questions!"),

("Everyday Questions", ["thank you", "thanks"],
 "You're welcome! 😊"),

("Everyday Questions", ["good morning"],
 "Good morning! Hope your day goes well."),

("Everyday Questions", ["good night"],
 "Good night! Rest well and take care."),

("Everyday Questions", ["what can you do"],
 "I can answer questions from my FAQ database about AI, programming, computer science, projects, study, careers, science, and general knowledge."),

("Everyday Questions", ["who created you"],
 "I was created as a student FAQ chatbot project using Python and Streamlit."),

("Everyday Questions", ["are you human"],
 "No, I'm a chatbot program. I match your questions with answers stored in my FAQ database."),

("Everyday Questions", ["what is the meaning of life"],
 "People find meaning in different ways, such as relationships, learning, creativity, helping others, and pursuing meaningful goals."),

# CHATBOT QUESTIONS
("ChatGPT Questions", ["are you chatgpt"],
 "No. I'm Ron AI, a simple FAQ chatbot built with Python and Streamlit. I'm not ChatGPT."),

("ChatGPT Questions", ["how do chatbots work"],
 "Chatbots receive user messages and generate or select responses. This FAQ chatbot uses keyword matching to find stored answers."),

("ChatGPT Questions", ["what is a faq"],
 "FAQ stands for Frequently Asked Questions. It is a collection of common questions and their answers."),

("ChatGPT Questions", ["how do you answer"],
 "I compare the words in your message with keywords stored in my FAQ database and return a matching answer."),

("ChatGPT Questions", ["can you learn"],
 "This version does not learn automatically. Its answers change only when its FAQ database or code is updated."),

]

# -------------------- FUNCTIONS --------------------

def normalize(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return " ".join(text.split())


def find_answer(user_text):
    question = normalize(user_text)
    matches = []

    for category, keywords, answer in faqs:
        for keyword in keywords:
            keyword = normalize(keyword)

            if keyword and keyword in question:
                matches.append((len(keyword), answer))

    if matches:
        matches.sort(key=lambda item: item[0], reverse=True)
        return matches[0][1]

    return None


def display_message(role, content):
    safe_content = html.escape(content).replace("\n", "<br>")

    if role == "user":
        row_class = "user"
        bubble_class = "user-bubble"
    else:
        row_class = "assistant"
        bubble_class = "assistant-bubble"

    st.markdown(
        f"""
        <div class="chat-row {row_class}">
            <div class="chat-bubble {bubble_class}">
                {safe_content}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# -------------------- HEADER --------------------

st.markdown("""
<div class="hero">
    <h1>🤖 Ron AI</h1>
    <p>Your knowledge companion. Ask me anything from my FAQ library.</p>
</div>
""", unsafe_allow_html=True)

# -------------------- CHAT STATE --------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------- WELCOME MESSAGE --------------------

if not st.session_state.messages:
    display_message(
        "assistant",
        "Hey there! 👋 I'm Ron AI.\n\nAsk me about AI, programming, computer science, projects, careers, science, general knowledge, and more."
    )

# -------------------- DISPLAY CHAT --------------------

for message in st.session_state.messages:
    display_message(
        message["role"],
        message["content"]
    )

# -------------------- CHAT INPUT --------------------

user_input = st.chat_input("Message Ron AI...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    answer = find_answer(user_input)

    if answer:
        response = answer
    else:
        response = random.choice([
            "I couldn't find an answer to that in my FAQ database yet. Try asking in another way.",
            "I don't have an answer stored for that question yet. Try asking about AI, programming, or general knowledge.",
            "That question isn't in my FAQ library yet. You can add it to my database later."
        ])

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()

# -------------------- CLEAR CHAT --------------------

if st.session_state.messages:
    st.markdown("---")

    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()
