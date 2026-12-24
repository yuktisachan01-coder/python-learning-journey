import pyttsx3

# 1. Initialize the engine
engine = pyttsx3.init()

# 2. Queue the text to be spoken
engine.say("hey i am good")

# 3. Process and wait until speaking finishes
engine.runAndWait()
