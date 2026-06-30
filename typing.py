import time

text = "the quick brown fox jumps over the lazy dog"

# show the text and wait for the user to signal that they are ready\
print("\nTyping speed tracker\n")
print(f"Type this sentence: \n\n {text}\n")
input("Press Enter when you are ready to start...")
print("\nGo!\n")

# starting the timer and capturing input
startTime = time.time()
typedText = input("> ")
endTime = time.time()

# if nothing has been typed
if not text.strip():
    print("\nYou did not type anything. Please run the program again.")
    exit()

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

# display the results
print("\n Results \n")
print(f"Time taken: {seconds:.1f} seconds")
print(f"WPM: {wpm:.1f}")
print(f"Accuracy: {accuracy:.1f}%")

# display any potential errors
if typedText != text:
    print("\nYour input vs target text (x marks an incorrect character):\n")
    diff = ""
    for i in range(min(len(text), len(typedText))):
        if typedText[i] == text[i]:
            diff += " "
        else:
            diff += "x"
    
    # marking any missing characters at the end
    if len(typedText) < len(text): 
        diff += "x"*(len(text)-len(typedText))
    print(f" {text}")
    print(f" {diff}")
else: 
    print("\nPerfect typing!")