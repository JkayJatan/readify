import pyttsx3
import PyPDF2
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# Hide tkinter window
Tk().withdraw()

# Select PDF
book = askopenfilename()

# Read PDF
pdfreader = PyPDF2.PdfReader(book)
pages = len(pdfreader.pages)

# Initialize voice engine
engine = pyttsx3.init()

# Change voice (try 0,1,2... for best one)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

# Improve voice settings
engine.setProperty('rate', 140)
engine.setProperty('volume', 1.0)

# Read PDF
for num in range(pages):
    page = pdfreader.pages[num]
    text = page.extract_text()

    if text:
        text = text.replace("\n", ". ")
        print(f"Reading page {num+1}")
        engine.say(text)
    else:
        print(f"No text on page {num+1}")

engine.runAndWait()