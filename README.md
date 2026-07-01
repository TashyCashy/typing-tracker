# typing-tracker
A desktop application built with Python that measures typing speed and accuracy in real time. The user types a target sentence and receives instant feedback on their words per minute (WPM) and accuracy when completed.

## Features
- calculates WPM using the standard 5 characters per word formula
- calculates accuracy by comparing typed text to the target character by character
- disables the input box once the target text is completed to lock in the result
- colour coded feedback: green for perfect typing, blue for completed with errors

## How it works
1. A target sentence is displayed on the screen.
2. The timer starts on the first key press.
3. Once the full target text has been typed, the application calculates and displays WPM and accuracy.
4. The input box is disabled to prevent further changes.

## Technologies used
- Python
- Tkinter (built-in Python GUI library)

##  How to run
1. Make sure Python is installed on your machine.
2. Clone the repository or download the script.
3. Run the following command in your terminal: python typing_tracker.py
