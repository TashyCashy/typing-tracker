import tkinter as tk
import time
import random

# sentences the app picks from, a new random one is chosen each round
sentences = ["the quick brown fox jumps over the lazy dog", "pack my box with five dozen liqour jugs",
             "how vexingly quick daft zebras jump", "sphinx of black quartz judge my vow",
             "practice makes progress and progress makes speed", "a steady rhythm will always beat a frantic rush",
             "good code is written once and read many times", "small improvements every day add up to big results",]

text = ""
startTime = None

def newRound():
    global text, startTime

    # pick a new sentence (never the same one twice in a row)
    newText = random.choice(sentences)
    while newText == text:
        newText = random.choice(sentences)
    text = newText
    startTime = None

    targetLabel.config(text=text)
    textArea.config(state="normal")
    textArea.delete("1.0", "end")
    textArea.focus_set()
    feedbackLabel.config(text="Start typing...", fg="gray")
    
def checkTyping(event):
    global startTime
    typedText = textArea.get("1.0", "end-1c")

    # if nothing has been typed
    if not typedText.strip():
        return

    # start the timer on the first key press
    if startTime is None:
        startTime = time.time()
    
    if len(typedText) >= len(text):
        endTime = time.time()
        # time calculation 
        seconds = endTime - startTime
        timeMinutes = seconds/60

        # calculating WPM (the formula counts every 5 characters as one word)
        numWords = len(text)/5
        wpm = numWords/timeMinutes

        # calculating accuracy (compare the typed text to the target character by character)
        correctCharacters = 0
        for i in range(min(len(text), len(typedText))):
            if typedText[i] == text[i]:
                correctCharacters += 1

        accuracy = (correctCharacters/len(text))*100

        if typedText==text:
            feedbackLabel.config(text=f"Perfect typing! WPM: {wpm:.1f} | Accuracy: {accuracy:.1f}%", fg="green")
        else: 
            feedbackLabel.config(text=f"Complete! WPM: {wpm:.1f} | Accuracy: {accuracy:.1f}%", fg="blue")

        # disabling text area so that they cannot continue typing
        textArea.config(state="disabled")

    else:
        feedbackLabel.config(text="Keep typing...", fg="gray")

# main window
root = tk.Tk()
root.title("WPM Application")
root.geometry("600x300")

# showing the target text
tk.Label(root, text="Type this sentence:", font=("Arial", 11)).pack(pady=(15, 0))
targetLabel = tk.Label(root, text="", font=("Arial", 14, "bold"), wraplength=540)
targetLabel.pack(pady=5)

# input box
textArea = tk.Text(root, width=50, height=5, font=("Consolas", 12))
textArea.pack(pady=20) #places the input box inside the window

# connecting to the keystroke
textArea.bind("<KeyRelease>", checkTyping)
# stops pasting the answer in, so the speed result stays honest
textArea.bind("<<Paste>>", lambda event: "break")

# output
feedbackLabel = tk.Label(root, text = "Start typing...", font=("Arial", 12))
feedbackLabel.pack(pady=5)

# restart button
restartButton = tk.Button(root, text="Restart", font=("Arial", 11), command=newRound)
restartButton.pack(pady=10)

# load the first sentence
newRound()

# start the application event loop
root.mainloop()
