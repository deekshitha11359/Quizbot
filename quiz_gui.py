import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os
from datetime import date

# ============================================================
# QUIZ QUESTIONS
# ============================================================

QUIZ_BANK = {

    "General Knowledge": [
        {
            "question": "What is the capital of India?",
            "options": ["Mumbai", "New Delhi", "Chennai", "Kolkata"],
            "answer": 1,
            "hint": "It is also the seat of the Government of India.",
            "difficulty": "Easy"
        },
        {
            "question": "Who is known as the Father of the Nation in India?",
            "options": [
                "Jawaharlal Nehru",
                "Mahatma Gandhi",
                "Sardar Patel",
                "Subhash Chandra Bose"
            ],
            "answer": 1,
            "hint": "His first name was Mohandas.",
            "difficulty": "Easy"
        },
        {
            "question": "How many continents are there?",
            "options": ["5", "6", "7", "8"],
            "answer": 2,
            "hint": "Asia is one of them.",
            "difficulty": "Easy"
        },
        {
            "question": "Which is the largest ocean?",
            "options": [
                "Atlantic Ocean",
                "Indian Ocean",
                "Arctic Ocean",
                "Pacific Ocean"
            ],
            "answer": 3,
            "hint": "It lies between Asia and the Americas.",
            "difficulty": "Medium"
        },
        {
            "question": "Which is the highest mountain in the world?",
            "options": [
                "K2",
                "Mount Everest",
                "Kangchenjunga",
                "Mount Fuji"
            ],
            "answer": 1,
            "hint": "It is located in the Himalayas.",
            "difficulty": "Easy"
        }
    ],

    "AI": [
        {
            "question": "What does AI stand for?",
            "options": [
                "Automatic Internet",
                "Artificial Intelligence",
                "Advanced Information",
                "Automated Input"
            ],
            "answer": 1,
            "hint": "It is the technology that enables machines to simulate human intelligence.",
            "difficulty": "Easy"
        },
        {
            "question": "Which of these is a branch of AI?",
            "options": [
                "Machine Learning",
                "Keyboard Learning",
                "Screen Learning",
                "Mouse Learning"
            ],
            "answer": 0,
            "hint": "It allows computers to learn from data.",
            "difficulty": "Easy"
        },
        {
            "question": "What does ML stand for?",
            "options": [
                "Machine Learning",
                "Manual Language",
                "Machine Language",
                "Modern Learning"
            ],
            "answer": 0,
            "hint": "It is commonly used with AI.",
            "difficulty": "Easy"
        },
        {
            "question": "Which technology is used to understand human language?",
            "options": [
                "NLP",
                "GPS",
                "USB",
                "RAM"
            ],
            "answer": 0,
            "hint": "The P stands for Processing.",
            "difficulty": "Medium"
        },
        {
            "question": "Which of these is an example of generative AI?",
            "options": [
                "Chatbot that generates text",
                "Calculator",
                "Keyboard",
                "Monitor"
            ],
            "answer": 0,
            "hint": "Generative AI creates new content.",
            "difficulty": "Medium"
        }
    ],

    "Sports": [
        {
            "question": "How many players are there in a cricket team?",
            "options": ["9", "10", "11", "12"],
            "answer": 2,
            "hint": "A cricket team has eleven players.",
            "difficulty": "Easy"
        },
        {
            "question": "Which sport uses a shuttlecock?",
            "options": [
                "Tennis",
                "Badminton",
                "Football",
                "Hockey"
            ],
            "answer": 1,
            "hint": "It is played with a racket.",
            "difficulty": "Easy"
        },
        {
            "question": "Which country hosted the 2016 Summer Olympics?",
            "options": [
                "China",
                "Brazil",
                "Japan",
                "India"
            ],
            "answer": 1,
            "hint": "The host city was Rio de Janeiro.",
            "difficulty": "Medium"
        },
        {
            "question": "Who is famous as the Flying Sikh?",
            "options": [
                "Milkha Singh",
                "Kapil Dev",
                "Sachin Tendulkar",
                "Dhyan Chand"
            ],
            "answer": 0,
            "hint": "He was a famous Indian athlete.",
            "difficulty": "Easy"
        },
        {
            "question": "How many rings are there in the Olympic symbol?",
            "options": ["4", "5", "6", "7"],
            "answer": 1,
            "hint": "The number is between four and six.",
            "difficulty": "Easy"
        }
    ],

    "World": [
        {
            "question": "Which is the largest country by area?",
            "options": [
                "China",
                "Canada",
                "Russia",
                "USA"
            ],
            "answer": 2,
            "hint": "It spans Europe and Asia.",
            "difficulty": "Medium"
        },
        {
            "question": "Which is the smallest country in the world?",
            "options": [
                "Monaco",
                "Vatican City",
                "Maldives",
                "Singapore"
            ],
            "answer": 1,
            "hint": "It is located inside Rome.",
            "difficulty": "Medium"
        },
        {
            "question": "Which is the longest river in South America?",
            "options": [
                "Nile",
                "Amazon",
                "Yangtze",
                "Mississippi"
            ],
            "answer": 1,
            "hint": "It flows through Brazil.",
            "difficulty": "Medium"
        },
        {
            "question": "Which country is famous for the Eiffel Tower?",
            "options": [
                "Italy",
                "Germany",
                "France",
                "Spain"
            ],
            "answer": 2,
            "hint": "Its capital is Paris.",
            "difficulty": "Easy"
        },
        {
            "question": "Which desert is the largest hot desert?",
            "options": [
                "Gobi",
                "Sahara",
                "Thar",
                "Kalahari"
            ],
            "answer": 1,
            "hint": "It is in North Africa.",
            "difficulty": "Easy"
        }
    ],

    "Nation": [
        {
            "question": "What is the national animal of India?",
            "options": [
                "Lion",
                "Tiger",
                "Elephant",
                "Peacock"
            ],
            "answer": 1,
            "hint": "It is a large striped cat.",
            "difficulty": "Easy"
        },
        {
            "question": "What is the national bird of India?",
            "options": [
                "Parrot",
                "Peacock",
                "Sparrow",
                "Eagle"
            ],
            "answer": 1,
            "hint": "It is known for its colorful feathers.",
            "difficulty": "Easy"
        },
        {
            "question": "What is the national flower of India?",
            "options": [
                "Rose",
                "Lotus",
                "Sunflower",
                "Jasmine"
            ],
            "answer": 1,
            "hint": "It grows in water.",
            "difficulty": "Easy"
        },
        {
            "question": "When is Independence Day celebrated in India?",
            "options": [
                "26 January",
                "15 August",
                "2 October",
                "14 November"
            ],
            "answer": 1,
            "hint": "It is celebrated in August.",
            "difficulty": "Easy"
        },
        {
            "question": "When is Republic Day celebrated in India?",
            "options": [
                "15 August",
                "26 January",
                "2 October",
                "1 May"
            ],
            "answer": 1,
            "hint": "It is celebrated in January.",
            "difficulty": "Easy"
        }
    ],

    "Science": [
        {
            "question": "What is the chemical formula of water?",
            "options": ["CO2", "H2O", "O2", "NaCl"],
            "answer": 1,
            "hint": "It contains two hydrogen atoms and one oxygen atom.",
            "difficulty": "Easy"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": [
                "Earth",
                "Mars",
                "Venus",
                "Jupiter"
            ],
            "answer": 1,
            "hint": "It is the fourth planet from the Sun.",
            "difficulty": "Easy"
        },
        {
            "question": "What force pulls objects toward Earth?",
            "options": [
                "Friction",
                "Gravity",
                "Magnetism",
                "Pressure"
            ],
            "answer": 1,
            "hint": "It keeps us on the ground.",
            "difficulty": "Easy"
        },
        {
            "question": "Which gas do humans need for breathing?",
            "options": [
                "Carbon dioxide",
                "Oxygen",
                "Nitrogen",
                "Hydrogen"
            ],
            "answer": 1,
            "hint": "It makes up about 21% of Earth's atmosphere.",
            "difficulty": "Easy"
        },
        {
            "question": "What is the center of an atom called?",
            "options": [
                "Electron",
                "Nucleus",
                "Proton",
                "Shell"
            ],
            "answer": 1,
            "hint": "Protons and neutrons are found there.",
            "difficulty": "Medium"
        }
    ],

    "Technology": [
        {
            "question": "Which language is commonly used for AI and data science?",
            "options": [
                "Python",
                "HTML",
                "CSS",
                "SQL"
            ],
            "answer": 0,
            "hint": "It is known for its simple syntax.",
            "difficulty": "Easy"
        },
        {
            "question": "What does CPU stand for?",
            "options": [
                "Central Processing Unit",
                "Computer Personal Unit",
                "Central Program Utility",
                "Computer Processing Utility"
            ],
            "answer": 0,
            "hint": "It is often called the brain of a computer.",
            "difficulty": "Easy"
        },
        {
            "question": "What does RAM stand for?",
            "options": [
                "Random Access Memory",
                "Read Access Memory",
                "Rapid Action Machine",
                "Random Application Module"
            ],
            "answer": 0,
            "hint": "It is temporary computer memory.",
            "difficulty": "Easy"
        },
        {
            "question": "Which company developed Android?",
            "options": [
                "Apple",
                "Google",
                "Microsoft",
                "IBM"
            ],
            "answer": 1,
            "hint": "It also develops the Google search engine.",
            "difficulty": "Easy"
        },
        {
            "question": "What does URL stand for?",
            "options": [
                "Uniform Resource Locator",
                "Universal Reading Link",
                "User Resource Link",
                "Uniform Read Locator"
            ],
            "answer": 0,
            "hint": "It is the address of a web resource.",
            "difficulty": "Medium"
        }
    ],

    "History": [
        {
            "question": "Who was the first Prime Minister of India?",
            "options": [
                "Mahatma Gandhi",
                "Jawaharlal Nehru",
                "Sardar Patel",
                "Rajendra Prasad"
            ],
            "answer": 1,
            "hint": "He served from 1947 to 1964.",
            "difficulty": "Easy"
        },
        {
            "question": "Who built the Taj Mahal?",
            "options": [
                "Akbar",
                "Shah Jahan",
                "Aurangzeb",
                "Babur"
            ],
            "answer": 1,
            "hint": "He built it in memory of Mumtaz Mahal.",
            "difficulty": "Easy"
        },
        {
            "question": "Who discovered the sea route to India from Europe?",
            "options": [
                "Christopher Columbus",
                "Vasco da Gama",
                "Marco Polo",
                "Ferdinand Magellan"
            ],
            "answer": 1,
            "hint": "He was a Portuguese explorer.",
            "difficulty": "Medium"
        },
        {
            "question": "The Quit India Movement started in which year?",
            "options": [
                "1930",
                "1942",
                "1947",
                "1920"
            ],
            "answer": 1,
            "hint": "It started during World War II.",
            "difficulty": "Medium"
        },
        {
            "question": "Who wrote the Indian national anthem?",
            "options": [
                "Rabindranath Tagore",
                "Bankim Chandra Chatterjee",
                "Sarojini Naidu",
                "Subhash Chandra Bose"
            ],
            "answer": 0,
            "hint": "He was a Nobel Prize winner.",
            "difficulty": "Easy"
        }
    ],

    "Geography": [
        {
            "question": "Which is the largest continent?",
            "options": [
                "Africa",
                "Asia",
                "Europe",
                "Australia"
            ],
            "answer": 1,
            "hint": "India is located in this continent.",
            "difficulty": "Easy"
        },
        {
            "question": "Which line divides Earth into Northern and Southern Hemispheres?",
            "options": [
                "Tropic of Cancer",
                "Equator",
                "Prime Meridian",
                "Arctic Circle"
            ],
            "answer": 1,
            "hint": "It is at 0 degrees latitude.",
            "difficulty": "Easy"
        },
        {
            "question": "Which is the longest river in India?",
            "options": [
                "Yamuna",
                "Ganga",
                "Godavari",
                "Narmada"
            ],
            "answer": 1,
            "hint": "It is one of India's most important rivers.",
            "difficulty": "Easy"
        },
        {
            "question": "Which is the highest plateau in the world?",
            "options": [
                "Deccan Plateau",
                "Tibetan Plateau",
                "Colorado Plateau",
                "Patagonian Plateau"
            ],
            "answer": 1,
            "hint": "It is located north of the Himalayas.",
            "difficulty": "Hard"
        },
        {
            "question": "Which ocean is south of India?",
            "options": [
                "Atlantic Ocean",
                "Pacific Ocean",
                "Indian Ocean",
                "Arctic Ocean"
            ],
            "answer": 2,
            "hint": "India is named after it.",
            "difficulty": "Easy"
        }
    ],

    "Movies": [
        {
            "question": "Which industry is known as Bollywood?",
            "options": [
                "Hindi film industry",
                "Tamil film industry",
                "Kannada film industry",
                "Telugu film industry"
            ],
            "answer": 0,
            "hint": "It is mainly based in Mumbai.",
            "difficulty": "Easy"
        },
        {
            "question": "Which award is India's highest civilian award?",
            "options": [
                "Padma Shri",
                "Bharat Ratna",
                "Padma Bhushan",
                "Arjuna Award"
            ],
            "answer": 1,
            "hint": "It means 'Jewel of India'.",
            "difficulty": "Easy"
        },
        {
            "question": "Which film industry is based mainly in Chennai?",
            "options": [
                "Kollywood",
                "Bollywood",
                "Tollywood",
                "Sandalwood"
            ],
            "answer": 0,
            "hint": "It refers to Tamil cinema.",
            "difficulty": "Medium"
        },
        {
            "question": "Sandalwood commonly refers to which film industry?",
            "options": [
                "Kannada",
                "Hindi",
                "Malayalam",
                "Bengali"
            ],
            "answer": 0,
            "hint": "It is based mainly in Karnataka.",
            "difficulty": "Easy"
        },
        {
            "question": "Tollywood commonly refers to which Indian film industries?",
            "options": [
                "Only Hindi",
                "Telugu cinema",
                "Only Kannada",
                "Only Marathi"
            ],
            "answer": 1,
            "hint": "It is strongly associated with Telugu cinema.",
            "difficulty": "Medium"
        }
    ],

    "Computer": [
        {
            "question": "Which device is used to type text into a computer?",
            "options": [
                "Monitor",
                "Keyboard",
                "Speaker",
                "Printer"
            ],
            "answer": 1,
            "hint": "It has keys.",
            "difficulty": "Easy"
        },
        {
            "question": "Which is an operating system?",
            "options": [
                "Windows",
                "Python",
                "Google",
                "HTML"
            ],
            "answer": 0,
            "hint": "Microsoft develops it.",
            "difficulty": "Easy"
        },
        {
            "question": "What does HTML stand for?",
            "options": [
                "HyperText Markup Language",
                "HighText Machine Language",
                "Hyper Tool Markup Language",
                "Home Tool Markup Language"
            ],
            "answer": 0,
            "hint": "It is used to structure web pages.",
            "difficulty": "Medium"
        },
        {
            "question": "Which storage device uses flash memory?",
            "options": [
                "SSD",
                "CD only",
                "Floppy disk",
                "Paper"
            ],
            "answer": 0,
            "hint": "It has no moving parts.",
            "difficulty": "Medium"
        },
        {
            "question": "What is Python?",
            "options": [
                "A programming language",
                "A computer",
                "An operating system",
                "A browser"
            ],
            "answer": 0,
            "hint": "You are using it to build this quiz.",
            "difficulty": "Easy"
        }
    ],

    "Mathematics": [
        {
            "question": "What is 5 + 7?",
            "options": ["10", "11", "12", "13"],
            "answer": 2,
            "hint": "Add five and seven.",
            "difficulty": "Easy"
        },
        {
            "question": "What is 10 × 5?",
            "options": ["15", "50", "55", "100"],
            "answer": 1,
            "hint": "Multiply 10 by 5.",
            "difficulty": "Easy"
        },
        {
            "question": "What is the square root of 81?",
            "options": ["7", "8", "9", "10"],
            "answer": 2,
            "hint": "9 × 9 = ?",
            "difficulty": "Easy"
        },
        {
            "question": "What is 15% of 100?",
            "options": ["10", "15", "20", "25"],
            "answer": 1,
            "hint": "15 out of 100.",
            "difficulty": "Easy"
        },
        {
            "question": "What is the value of 2³?",
            "options": ["4", "6", "8", "9"],
            "answer": 2,
            "hint": "2 × 2 × 2.",
            "difficulty": "Easy"
        }
    ]
}


# ============================================================
# TRANSLATIONS
# ============================================================

LANGUAGES = [
    "English",
    "Kannada",
    "Hindi",
    "Tamil",
    "Telugu",
    "Marathi"
]

TRANSLATIONS = {
    "English": {
        "welcome": "🧠 QUIZ MASTER",
        "player": "Player Name",
        "language": "Language",
        "topic": "Topic",
        "questions": "Number of Questions",
        "difficulty": "Difficulty",
        "start": "🚀 START QUIZ",
        "leaderboard": "🏆 LEADERBOARD",
        "highest": "Highest Score",
        "question": "Question",
        "next": "NEXT",
        "hint": "💡 HINT",
        "fifty": "🆘 50:50",
        "skip": "⏭️ SKIP",
        "time": "Time",
        "score": "Score",
        "correct": "Correct!",
        "wrong": "Wrong!",
        "finished": "QUIZ COMPLETED!",
        "play_again": "🔄 PLAY AGAIN",
        "home": "🏠 HOME",
        "exit": "EXIT",
        "daily": "🌟 DAILY CHALLENGE",
        "achievements": "🏅 ACHIEVEMENTS",
        "winner": "🏆 WINNER"
    },

    "Kannada": {
        "welcome": "🧠 ಕ್ವಿಜ್ ಮಾಸ್ಟರ್",
        "player": "ಆಟಗಾರರ ಹೆಸರು",
        "language": "ಭಾಷೆ",
        "topic": "ವಿಷಯ",
        "questions": "ಪ್ರಶ್ನೆಗಳ ಸಂಖ್ಯೆ",
        "difficulty": "ಕಠಿಣತೆ",
        "start": "🚀 ಕ್ವಿಜ್ ಪ್ರಾರಂಭಿಸಿ",
        "leaderboard": "🏆 ಅಗ್ರ ಅಂಕಗಳು",
        "highest": "ಅತಿ ಹೆಚ್ಚು ಅಂಕ",
        "question": "ಪ್ರಶ್ನೆ",
        "next": "ಮುಂದೆ",
        "hint": "💡 ಸುಳಿವು",
        "fifty": "🆘 50:50",
        "skip": "⏭️ ಬಿಟ್ಟುಬಿಡಿ",
        "time": "ಸಮಯ",
        "score": "ಅಂಕ",
        "correct": "ಸರಿಯಾಗಿದೆ!",
        "wrong": "ತಪ್ಪಾಗಿದೆ!",
        "finished": "ಕ್ವಿಜ್ ಪೂರ್ಣಗೊಂಡಿದೆ!",
        "play_again": "🔄 ಮತ್ತೆ ಆಡಿ",
        "home": "🏠 ಮುಖಪುಟ",
        "exit": "ನಿರ್ಗಮಿಸಿ",
        "daily": "🌟 ಇಂದಿನ ಸವಾಲು",
        "achievements": "🏅 ಸಾಧನೆಗಳು",
        "winner": "🏆 ವಿಜೇತ"
    },

    "Hindi": {
        "welcome": "🧠 क्विज मास्टर",
        "player": "खिलाड़ी का नाम",
        "language": "भाषा",
        "topic": "विषय",
        "questions": "प्रश्नों की संख्या",
        "difficulty": "कठिनाई",
        "start": "🚀 क्विज शुरू करें",
        "leaderboard": "🏆 लीडरबोर्ड",
        "highest": "उच्चतम स्कोर",
        "question": "प्रश्न",
        "next": "आगे",
        "hint": "💡 संकेत",
        "fifty": "🆘 50:50",
        "skip": "⏭️ छोड़ें",
        "time": "समय",
        "score": "स्कोर",
        "correct": "सही!",
        "wrong": "गलत!",
        "finished": "क्विज पूरा हुआ!",
        "play_again": "🔄 फिर खेलें",
        "home": "🏠 होम",
        "exit": "बाहर निकलें",
        "daily": "🌟 आज की चुनौती",
        "achievements": "🏅 उपलब्धियां",
        "winner": "🏆 विजेता"
    },

    "Tamil": {
        "welcome": "🧠 வினாடி வினா மாஸ்டர்",
        "player": "வீரர் பெயர்",
        "language": "மொழி",
        "topic": "தலைப்பு",
        "questions": "கேள்விகளின் எண்ணிக்கை",
        "difficulty": "சிரமம்",
        "start": "🚀 வினாடி வினா தொடங்கு",
        "leaderboard": "🏆 முன்னணி மதிப்பெண்கள்",
        "highest": "அதிக மதிப்பெண்",
        "question": "கேள்வி",
        "next": "அடுத்து",
        "hint": "💡 குறிப்பு",
        "fifty": "🆘 50:50",
        "skip": "⏭️ தவிர்",
        "time": "நேரம்",
        "score": "மதிப்பெண்",
        "correct": "சரி!",
        "wrong": "தவறு!",
        "finished": "வினாடி வினா முடிந்தது!",
        "play_again": "🔄 மீண்டும் விளையாடு",
        "home": "🏠 முகப்பு",
        "exit": "வெளியேறு",
        "daily": "🌟 இன்றைய சவால்",
        "achievements": "🏅 சாதனைகள்",
        "winner": "🏆 வெற்றியாளர்"
    },

    "Telugu": {
        "welcome": "🧠 క్విజ్ మాస్టర్",
        "player": "ఆటగాడి పేరు",
        "language": "భాష",
        "topic": "విషయం",
        "questions": "ప్రశ్నల సంఖ్య",
        "difficulty": "కష్టం",
        "start": "🚀 క్విజ్ ప్రారంభించండి",
        "leaderboard": "🏆 లీడర్‌బోర్డ్",
        "highest": "అత్యధిక స్కోర్",
        "question": "ప్రశ్న",
        "next": "తదుపరి",
        "hint": "💡 సూచన",
        "fifty": "🆘 50:50",
        "skip": "⏭️ దాటవేయి",
        "time": "సమయం",
        "score": "స్కోర్",
        "correct": "సరైనది!",
        "wrong": "తప్పు!",
        "finished": "క్విజ్ పూర్తయింది!",
        "play_again": "🔄 మళ్లీ ఆడండి",
        "home": "🏠 హోమ్",
        "exit": "నిష్క్రమించండి",
        "daily": "🌟 నేటి సవాలు",
        "achievements": "🏅 విజయాలు",
        "winner": "🏆 విజేత"
    },

    "Marathi": {
        "welcome": "🧠 क्विझ मास्टर",
        "player": "खेळाडूचे नाव",
        "language": "भाषा",
        "topic": "विषय",
        "questions": "प्रश्नांची संख्या",
        "difficulty": "अडचण",
        "start": "🚀 क्विझ सुरू करा",
        "leaderboard": "🏆 लीडरबोर्ड",
        "highest": "सर्वोच्च गुण",
        "question": "प्रश्न",
        "next": "पुढे",
        "hint": "💡 संकेत",
        "fifty": "🆘 50:50",
        "skip": "⏭️ वगळा",
        "time": "वेळ",
        "score": "गुण",
        "correct": "बरोबर!",
        "wrong": "चूक!",
        "finished": "क्विझ पूर्ण झाली!",
        "play_again": "🔄 पुन्हा खेळा",
        "home": "🏠 होम",
        "exit": "बाहेर पडा",
        "daily": "🌟 आजचे आव्हान",
        "achievements": "🏅 उपलब्धी",
        "winner": "🏆 विजेता"
    }
}


# ============================================================
# PRIZE LEVELS
# ============================================================

PRIZES = [
    "₹100",
    "₹500",
    "₹1,000",
    "₹2,000",
    "₹5,000",
    "₹10,000",
    "₹20,000",
    "₹50,000",
    "₹1,00,000",
    "₹10,00,000"
]


# ============================================================
# MAIN APPLICATION
# ============================================================

class QuizMaster:

    def __init__(self, root):

        self.root = root
        self.root.title("🧠 Quiz Master")
        self.root.geometry("1150x700")
        self.root.minsize(1000, 650)

        self.bg = "#101827"
        self.panel = "#172236"
        self.card = "#1F2D44"
        self.text = "#FFFFFF"
        self.accent = "#00C2FF"
        self.green = "#22C55E"
        self.red = "#EF4444"
        self.gold = "#FACC15"

        self.root.configure(bg=self.bg)

        self.scores_file = "quiz_scores.json"

        self.scores = self.load_scores()

        self.player_name = ""
        self.language = "English"
        self.topic = "General Knowledge"
        self.difficulty = "All"
        self.question_limit = 5

        self.questions = []
        self.current_question = 0
        self.score = 0
        self.correct_answers = 0
        self.time_left = 20

        self.timer_id = None

        self.fifty_used = False
        self.hint_used = False
        self.skip_used = False

        self.answer_buttons = []

        self.build_home()

    # ========================================================
    # SCORE FILE
    # ========================================================

    def load_scores(self):

        if os.path.exists(self.scores_file):

            try:

                with open(self.scores_file, "r", encoding="utf-8") as file:
                    return json.load(file)

            except:
                return []

        return []

    def save_score(self, name, score, total, topic):

        record = {
            "name": name,
            "score": score,
            "total": total,
            "topic": topic,
            "date": str(date.today())
        }

        self.scores.append(record)

        with open(self.scores_file, "w", encoding="utf-8") as file:
            json.dump(self.scores, file, indent=4)

    # ========================================================
    # CLEAR SCREEN
    # ========================================================

    def clear_screen(self):

        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

        for widget in self.root.winfo_children():
            widget.destroy()

    # ========================================================
    # HOME SCREEN
    # ========================================================

    def build_home(self):

        self.clear_screen()

        main = tk.Frame(self.root, bg=self.bg)
        main.pack(fill="both", expand=True)

        # ----------------------------------------------------
        # LEFT LEADERBOARD
        # ----------------------------------------------------

        left = tk.Frame(
            main,
            bg=self.panel,
            width=300
        )

        left.pack(side="left", fill="y", padx=(15, 8), pady=15)
        left.pack_propagate(False)

        tk.Label(
            left,
            text="🏆 LEADERBOARD",
            font=("Arial", 20, "bold"),
            fg=self.gold,
            bg=self.panel
        ).pack(pady=20)

        self.show_leaderboard(left)

        # ----------------------------------------------------
        # RIGHT MAIN AREA
        # ----------------------------------------------------

        right = tk.Frame(main, bg=self.bg)

        right.pack(
            side="right",
            fill="both",
            expand=True,
            padx=(8, 15),
            pady=15
        )

        tk.Label(
            right,
            text="🧠 QUIZ MASTER",
            font=("Arial", 32, "bold"),
            fg=self.accent,
            bg=self.bg
        ).pack(pady=(30, 5))

        tk.Label(
            right,
            text="🎯 Test your knowledge • Win points • Become the Quiz Master!",
            font=("Arial", 12),
            fg="#CBD5E1",
            bg=self.bg
        ).pack(pady=(0, 20))

        form = tk.Frame(
            right,
            bg=self.card,
            padx=35,
            pady=25
        )

        form.pack(fill="x", padx=40)

        # Player name

        tk.Label(
            form,
            text="👤 Player Name",
            font=("Arial", 13, "bold"),
            fg=self.text,
            bg=self.card
        ).grid(row=0, column=0, sticky="w", pady=10)

        self.name_entry = tk.Entry(
            form,
            font=("Arial", 13),
            bg="#FFFFFF",
            fg="#111827",
            width=30
        )

        self.name_entry.grid(
            row=0,
            column=1,
            padx=20,
            pady=10
        )

        # Language

        tk.Label(
            form,
            text="🌐 Language",
            font=("Arial", 13, "bold"),
            fg=self.text,
            bg=self.card
        ).grid(row=1, column=0, sticky="w", pady=10)

        self.language_var = tk.StringVar(value="English")

        language_menu = ttk.Combobox(
            form,
            textvariable=self.language_var,
            values=LANGUAGES,
            state="readonly",
            width=27
        )

        language_menu.grid(
            row=1,
            column=1,
            padx=20,
            pady=10
        )

        # Topic

        tk.Label(
            form,
            text="📚 Topic",
            font=("Arial", 13, "bold"),
            fg=self.text,
            bg=self.card
        ).grid(row=2, column=0, sticky="w", pady=10)

        self.topic_var = tk.StringVar(value="General Knowledge")

        topic_menu = ttk.Combobox(
            form,
            textvariable=self.topic_var,
            values=list(QUIZ_BANK.keys()),
            state="readonly",
            width=27
        )

        topic_menu.grid(
            row=2,
            column=1,
            padx=20,
            pady=10
        )

        # Questions

        tk.Label(
            form,
            text="🔢 Number of Questions",
            font=("Arial", 13, "bold"),
            fg=self.text,
            bg=self.card
        ).grid(row=3, column=0, sticky="w", pady=10)

        self.question_var = tk.StringVar(value="5")

        question_menu = ttk.Combobox(
            form,
            textvariable=self.question_var,
            values=["5", "10", "15", "20"],
            state="readonly",
            width=27
        )

        question_menu.grid(
            row=3,
            column=1,
            padx=20,
            pady=10
        )

        # Difficulty

        tk.Label(
            form,
            text="🎯 Difficulty",
            font=("Arial", 13, "bold"),
            fg=self.text,
            bg=self.card
        ).grid(row=4, column=0, sticky="w", pady=10)

        self.difficulty_var = tk.StringVar(value="All")

        difficulty_menu = ttk.Combobox(
            form,
            textvariable=self.difficulty_var,
            values=["All", "Easy", "Medium", "Hard"],
            state="readonly",
            width=27
        )

        difficulty_menu.grid(
            row=4,
            column=1,
            padx=20,
            pady=10
        )

        # ----------------------------------------------------
        # BUTTONS
        # ----------------------------------------------------

        tk.Button(
            right,
            text="🚀 START QUIZ",
            command=self.start_quiz,
            font=("Arial", 17, "bold"),
            bg=self.green,
            fg="white",
            activebackground="#16A34A",
            activeforeground="white",
            padx=40,
            pady=12,
            cursor="hand2"
        ).pack(pady=25)

        bottom = tk.Frame(right, bg=self.bg)
        bottom.pack()

        tk.Button(
            bottom,
            text="🌟 Daily Challenge",
            command=self.daily_challenge,
            font=("Arial", 11, "bold"),
            bg="#7C3AED",
            fg="white",
            padx=15,
            pady=8,
            cursor="hand2"
        ).pack(side="left", padx=5)

        tk.Button(
            bottom,
            text="🏅 Achievements",
            command=self.show_achievements,
            font=("Arial", 11, "bold"),
            bg="#D97706",
            fg="white",
            padx=15,
            pady=8,
            cursor="hand2"
        ).pack(side="left", padx=5)

        tk.Button(
            bottom,
            text="❌ Exit",
            command=self.root.destroy,
            font=("Arial", 11, "bold"),
            bg=self.red,
            fg="white",
            padx=15,
            pady=8,
            cursor="hand2"
        ).pack(side="left", padx=5)

    # ========================================================
    # LEADERBOARD
    # ========================================================

    def show_leaderboard(self, parent):

        if not self.scores:

            tk.Label(
                parent,
                text="No scores yet.\nBe the first Quiz Master!",
                font=("Arial", 12),
                fg="#CBD5E1",
                bg=self.panel,
                justify="center"
            ).pack(pady=20)

            return

        sorted_scores = sorted(
            self.scores,
            key=lambda x: x["score"] / max(x["total"], 1),
            reverse=True
        )

        top_scores = sorted_scores[:10]

        for index, item in enumerate(top_scores, start=1):

            percentage = int(
                item["score"] / max(item["total"], 1) * 100
            )

            text = (
                f"{index}. {item['name']}\n"
                f"   {item['score']}/{item['total']}  "
                f"({percentage}%)\n"
                f"   {item['topic']}"
            )

            tk.Label(
                parent,
                text=text,
                font=("Arial", 11),
                fg=self.text,
                bg=self.panel,
                justify="left",
                anchor="w"
            ).pack(
                fill="x",
                padx=20,
                pady=7
            )

        best = top_scores[0]

        tk.Label(
            parent,
            text=(
                f"\n🥇 Highest Score\n"
                f"{best['name']}\n"
                f"{best['score']}/{best['total']}"
            ),
            font=("Arial", 14, "bold"),
            fg=self.gold,
            bg=self.panel,
            justify="center"
        ).pack(pady=15)

    # ========================================================
    # START QUIZ
    # ========================================================

    def start_quiz(self):

        name = self.name_entry.get().strip()

        if not name:
            messagebox.showwarning(
                "Name Required",
                "Please enter your name."
            )
            return

        self.player_name = name
        self.language = self.language_var.get()
        self.topic = self.topic_var.get()
        self.difficulty = self.difficulty_var.get()

        self.question_limit = int(
            self.question_var.get()
        )

        available = QUIZ_BANK[self.topic]

        if self.difficulty != "All":

            filtered = [
                q for q in available
                if q["difficulty"] == self.difficulty
            ]

        else:

            filtered = available[:]

        if len(filtered) == 0:

            messagebox.showerror(
                "No Questions",
                "No questions available for this difficulty."
            )

            return

        if self.question_limit > len(filtered):

            self.question_limit = len(filtered)

        self.questions = random.sample(
            filtered,
            self.question_limit
        )

        self.current_question = 0
        self.score = 0
        self.correct_answers = 0

        self.fifty_used = False
        self.hint_used = False
        self.skip_used = False

        self.build_quiz_screen()

        self.display_question()

    # ========================================================
    # QUIZ SCREEN
    # ========================================================

    def build_quiz_screen(self):

        self.clear_screen()

        # Header

        header = tk.Frame(
            self.root,
            bg=self.panel,
            height=80
        )

        header.pack(
            fill="x",
            padx=15,
            pady=(15, 5)
        )

        self.score_label = tk.Label(
            header,
            text="Score: 0",
            font=("Arial", 15, "bold"),
            fg=self.gold,
            bg=self.panel
        )

        self.score_label.pack(
            side="left",
            padx=25
        )

        self.timer_label = tk.Label(
            header,
            text="⏱️ 20",
            font=("Arial", 15, "bold"),
            fg=self.red,
            bg=self.panel
        )

        self.timer_label.pack(
            side="right",
            padx=25
        )

        self.prize_label = tk.Label(
            header,
            text="Prize: ₹100",
            font=("Arial", 15, "bold"),
            fg=self.green,
            bg=self.panel
        )

        self.prize_label.pack()

        # Progress

        progress_frame = tk.Frame(
            self.root,
            bg=self.bg
        )

        progress_frame.pack(
            fill="x",
            padx=30,
            pady=10
        )

        self.progress = ttk.Progressbar(
            progress_frame,
            orient="horizontal",
            length=800,
            mode="determinate"
        )

        self.progress.pack(
            fill="x"
        )

        # Question

        self.question_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 19, "bold"),
            fg=self.text,
            bg=self.bg,
            wraplength=900,
            justify="center"
        )

        self.question_label.pack(
            pady=25
        )

        # Answer frame

        self.answers_frame = tk.Frame(
            self.root,
            bg=self.bg
        )

        self.answers_frame.pack(
            fill="x",
            padx=100
        )

        # Lifelines

        lifeline_frame = tk.Frame(
            self.root,
            bg=self.bg
        )

        lifeline_frame.pack(
            pady=25
        )

        self.fifty_button = tk.Button(
            lifeline_frame,
            text="🆘 50:50",
            command=self.use_fifty,
            font=("Arial", 11, "bold"),
            bg="#2563EB",
            fg="white",
            padx=15,
            pady=8,
            cursor="hand2"
        )

        self.fifty_button.pack(
            side="left",
            padx=5
        )

        self.hint_button = tk.Button(
            lifeline_frame,
            text="💡 HINT",
            command=self.use_hint,
            font=("Arial", 11, "bold"),
            bg="#7C3AED",
            fg="white",
            padx=15,
            pady=8,
            cursor="hand2"
        )

        self.hint_button.pack(
            side="left",
            padx=5
        )

        self.skip_button = tk.Button(
            lifeline_frame,
            text="⏭️ SKIP",
            command=self.use_skip,
            font=("Arial", 11, "bold"),
            bg="#D97706",
            fg="white",
            padx=15,
            pady=8,
            cursor="hand2"
        )

        self.skip_button.pack(
            side="left",
            padx=5
        )

    # ========================================================
    # DISPLAY QUESTION
    # ========================================================

    def display_question(self):

        self.time_left = 20

        for widget in self.answers_frame.winfo_children():
            widget.destroy()

        self.answer_buttons = []

        question = self.questions[
            self.current_question
        ]

        t = TRANSLATIONS[self.language]

        self.question_label.config(
            text=(
                f"{t['question']} "
                f"{self.current_question + 1}/"
                f"{len(self.questions)}\n\n"
                f"{question['question']}"
            )
        )

        self.progress["maximum"] = len(self.questions)

        self.progress["value"] = (
            self.current_question + 1
        )

        self.score_label.config(
            text=f"🏆 {t['score']}: {self.score}"
        )

        prize_index = min(
            self.current_question,
            len(PRIZES) - 1
        )

        self.prize_label.config(
            text=f"💰 Prize: {PRIZES[prize_index]}"
        )

        for index, option in enumerate(
            question["options"]
        ):

            button = tk.Button(
                self.answers_frame,
                text=f"{index + 1}. {option}",
                font=("Arial", 13, "bold"),
                bg=self.card,
                fg=self.text,
                activebackground=self.accent,
                activeforeground="white",
                padx=20,
                pady=13,
                anchor="w",
                cursor="hand2",
                command=lambda i=index:
                self.check_answer(i)
            )

            button.pack(
                fill="x",
                pady=6
            )

            self.answer_buttons.append(button)

        self.fifty_button.config(
            state="normal" if not self.fifty_used else "disabled"
        )

        self.hint_button.config(
            state="normal" if not self.hint_used else "disabled"
        )

        self.skip_button.config(
            state="normal" if not self.skip_used else "disabled"
        )

        self.start_timer()

    # ========================================================
    # TIMER
    # ========================================================

    def start_timer(self):

        if self.timer_id:

            self.root.after_cancel(
                self.timer_id
            )

        self.timer_label.config(
            text=f"⏱️ {self.time_left}"
        )

        if self.time_left > 0:

            self.time_left -= 1

            self.timer_id = self.root.after(
                1000,
                self.start_timer
            )

        else:

            self.time_out()

    # ========================================================
    # TIME OUT
    # ========================================================

    def time_out(self):

        messagebox.showwarning(
            "Time Up!",
            "⏰ Time is over!"
        )

        self.current_question += 1

        if self.current_question >= len(
            self.questions
        ):

            self.finish_quiz()

        else:

            self.display_question()

    # ========================================================
    # CHECK ANSWER
    # ========================================================

    def check_answer(self, selected):

        if self.timer_id:

            self.root.after_cancel(
                self.timer_id
            )

            self.timer_id = None

        question = self.questions[
            self.current_question
        ]

        correct = question["answer"]

        if selected == correct:

            self.correct_answers += 1

            self.score += 1

            self.answer_buttons[
                selected
            ].config(
                bg=self.green
            )

            messagebox.showinfo(
                "Correct!",
                "✅ Correct answer!\n\n+1 point"
            )

        else:

            self.answer_buttons[
                selected
            ].config(
                bg=self.red
            )

            self.answer_buttons[
                correct
            ].config(
                bg=self.green
            )

            messagebox.showerror(
                "Wrong!",
                f"❌ Wrong answer!\n\n"
                f"Correct answer:\n"
                f"{correct + 1}. "
                f"{question['options'][correct]}"
            )

        self.current_question += 1

        if self.current_question >= len(
            self.questions
        ):

            self.root.after(
                300,
                self.finish_quiz
            )

        else:

            self.root.after(
                300,
                self.display_question
            )

    # ========================================================
    # 50:50
    # ========================================================

    def use_fifty(self):

        if self.fifty_used:
            return

        self.fifty_used = True

        question = self.questions[
            self.current_question
        ]

        correct = question["answer"]

        wrong_options = [
            i for i in range(4)
            if i != correct
        ]

        remove = random.sample(
            wrong_options,
            2
        )

        for i in remove:

            self.answer_buttons[
                i
            ].config(
                state="disabled",
                text="❌ Removed"
            )

        self.fifty_button.config(
            state="disabled"
        )

    # ========================================================
    # HINT
    # ========================================================

    def use_hint(self):

        if self.hint_used:
            return

        self.hint_used = True

        question = self.questions[
            self.current_question
        ]

        messagebox.showinfo(
            "💡 Hint",
            question["hint"]
        )

        self.hint_button.config(
            state="disabled"
        )

    # ========================================================
    # SKIP
    # ========================================================

    def use_skip(self):

        if self.skip_used:
            return

        self.skip_used = True

        if self.timer_id:

            self.root.after_cancel(
                self.timer_id
            )

            self.timer_id = None

        self.current_question += 1

        if self.current_question >= len(
            self.questions
        ):

            self.finish_quiz()

        else:

            self.display_question()

    # ========================================================
    # FINISH QUIZ
    # ========================================================

    def finish_quiz(self):

        if self.timer_id:

            self.root.after_cancel(
                self.timer_id
            )

            self.timer_id = None

        self.save_score(
            self.player_name,
            self.score,
            len(self.questions),
            self.topic
        )

        self.show_result()

    # ========================================================
    # RESULT SCREEN
    # ========================================================

    def show_result(self):

        self.clear_screen()

        percentage = int(
            self.score /
            max(len(self.questions), 1)
            * 100
        )

        if percentage == 100:

            achievement = "💎 QUIZ GENIUS!"

        elif percentage >= 80:

            achievement = "🥇 QUIZ MASTER!"

        elif percentage >= 60:

            achievement = "🥈 SMART PLAYER!"

        elif percentage >= 40:

            achievement = "🥉 BEGINNER!"

        else:

            achievement = "📚 KEEP PRACTICING!"

        # Find highest score

        highest = max(
            self.scores,
            key=lambda x:
            x["score"] / max(x["total"], 1)
        )

        tk.Label(
            self.root,
            text="🎉 QUIZ COMPLETED!",
            font=("Arial", 32, "bold"),
            fg=self.gold,
            bg=self.bg
        ).pack(pady=30)

        result_frame = tk.Frame(
            self.root,
            bg=self.card,
            padx=60,
            pady=30
        )

        result_frame.pack()

        tk.Label(
            result_frame,
            text=f"Player: {self.player_name}",
            font=("Arial", 16, "bold"),
            fg=self.text,
            bg=self.card
        ).pack(pady=7)

        tk.Label(
            result_frame,
            text=f"Topic: {self.topic}",
            font=("Arial", 14),
            fg=self.text,
            bg=self.card
        ).pack(pady=7)

        tk.Label(
            result_frame,
            text=f"Correct Answers: {self.correct_answers}",
            font=("Arial", 14),
            fg=self.text,
            bg=self.card
        ).pack(pady=7)

        tk.Label(
            result_frame,
            text=(
                f"Score: {self.score}/"
                f"{len(self.questions)}"
            ),
            font=("Arial", 22, "bold"),
            fg=self.green,
            bg=self.card
        ).pack(pady=10)

        tk.Label(
            result_frame,
            text=f"{achievement}",
            font=("Arial", 18, "bold"),
            fg=self.gold,
            bg=self.card
        ).pack(pady=10)

        tk.Label(
            result_frame,
            text=(
                f"🏆 Highest Score:\n"
                f"{highest['name']} - "
                f"{highest['score']}/"
                f"{highest['total']}"
            ),
            font=("Arial", 14, "bold"),
            fg=self.accent,
            bg=self.card
        ).pack(pady=10)

        buttons = tk.Frame(
            self.root,
            bg=self.bg
        )

        buttons.pack(pady=30)

        tk.Button(
            buttons,
            text="🔄 PLAY AGAIN",
            command=self.build_home,
            font=("Arial", 13, "bold"),
            bg=self.green,
            fg="white",
            padx=25,
            pady=10,
            cursor="hand2"
        ).pack(side="left", padx=5)

        tk.Button(
            buttons,
            text="🏠 HOME",
            command=self.build_home,
            font=("Arial", 13, "bold"),
            bg=self.accent,
            fg="white",
            padx=25,
            pady=10,
            cursor="hand2"
        ).pack(side="left", padx=5)

        tk.Button(
            buttons,
            text="❌ EXIT",
            command=self.root.destroy,
            font=("Arial", 13, "bold"),
            bg=self.red,
            fg="white",
            padx=25,
            pady=10,
            cursor="hand2"
        ).pack(side="left", padx=5)

    # ========================================================
    # DAILY CHALLENGE
    # ========================================================

    def daily_challenge(self):

        self.name_entry.insert(
            0,
            ""
        )

        messagebox.showinfo(
            "🌟 Daily Challenge",
            "Today's challenge contains 5 random questions.\n\n"
            "Topic: General Knowledge\n"
            "Difficulty: Mixed\n"
            "Time: 20 seconds/question"
        )

        self.topic_var.set(
            "General Knowledge"
        )

        self.question_var.set("5")

        self.difficulty_var.set("All")

    # ========================================================
    # ACHIEVEMENTS
    # ========================================================

    def show_achievements(self):

        if not self.scores:

            messagebox.showinfo(
                "🏅 Achievements",
                "Play a quiz to unlock achievements!"
            )

            return

        total_games = len(self.scores)

        best_percentage = max(
            (
                x["score"] /
                max(x["total"], 1)
                * 100
            )
            for x in self.scores
        )

        achievements = []

        if total_games >= 1:
            achievements.append(
                "🎮 First Quiz - Completed"
            )

        if total_games >= 5:
            achievements.append(
                "🔥 Quiz Addict - 5 games"
            )

        if best_percentage >= 60:
            achievements.append(
                "🥈 Smart Player - 60%+"
            )

        if best_percentage >= 80:
            achievements.append(
                "🥇 Quiz Master - 80%+"
            )

        if best_percentage == 100:
            achievements.append(
                "💎 Quiz Genius - Perfect Score"
            )

        messagebox.showinfo(
            "🏅 Achievements",
            "\n".join(achievements)
        )


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = QuizMaster(root)

    root.mainloop()