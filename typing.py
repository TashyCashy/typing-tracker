import tkinter as tk
import time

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

        # calculating accuracy (compare the typed text to the tagert character by character)
        correctCharacters = 0
        for i in range(min(len(text), len(typedText))):
            if typedText[i] == text[i]:
                correctCharacters += 1

        accuracy = (correctCharacters/len(text))*100

    # targetPart = text[:len(typedText)]

        if typedText==text:
            feedbackLabel.config(text=f"Perfect typing! WPM: {wpm:.1f} | Accuracy: {accuracy:.1f}%", fg="green")
        else: 
            feedbackLabel.config(text=f"Complete! WPM: {wpm:.1f} | Accuracy: {accuracy:.1f}%", fg="blue")

        # disabling text area so that they cannot continue typing
        textArea.config(state="disabled")

    else:
        feedbackLabel.config(text="Keep typing...", fg="gray")

text = "the quick brown fox jumps over the lazy dog"
startTime = None

# main window
root = tk.Tk()
root.title("WPM Application")
root.geometry("300x200")

# showing the target text
tk.Label(root, text=f"Target: {text}").pack(pady=5)

# input box
textArea = tk.Text(root, width=50, height=5)
textArea.pack(pady=20) #places the input box inside the window

# connecting to the keystroke
textArea.bind("<KeyRelease>", checkTyping)

# output
feedbackLabel = tk.Label(root, text = "Start typing...", font=("Arial", 12))
feedbackLabel.pack(pady=5)

# start the application event loop
root.mainloop()