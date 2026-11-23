class Pet:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "makes a sound"

    def __str__(self):
        return self.name
