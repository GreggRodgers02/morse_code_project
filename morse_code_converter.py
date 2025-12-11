#TODO: Clear out letter list after filling morse_code list
class MorseConverter:
    def __init__(self):
        self.letters = []
        self.morse_code = []

    def convert(self, text):
        # Lowercase every letter
        lower_text = text.lower()
        lower_text = list(lower_text)
        #Add letter to list
        for letter in lower_text:
            self.letters.append(letter)
        # convert letter within the list into morse code
        for letter in self.letters:
            if letter == 'a':
                morse = '.-'
                self.morse_code.append(morse)
            elif letter == 'b':
                morse = '-...'
                self.morse_code.append(morse)
            elif letter == 'c':
                morse = '-.-.'
                self.morse_code.append(morse)
            elif letter == 'd':
                morse = '-..'
                self.morse_code.append(morse)
            elif letter == 'e':
                morse = '.'
                self.morse_code.append(morse)
            elif letter == 'f':
                morse = '..-.'
                self.morse_code.append(morse)
            elif letter == 'g':
                morse = '--.'
                self.morse_code.append(morse)
            elif letter == 'h':
                morse = '....'
                self.morse_code.append(morse)
            elif letter == 'i':
                morse = '..'
                self.morse_code.append(morse)
            elif letter == 'j':
                morse = '.---'
                self.morse_code.append(morse)
            elif letter == 'k':
                morse = '-.-'
                self.morse_code.append(morse)
            elif letter == 'l':
                morse = '.-..'
                self.morse_code.append(morse)
            elif letter == 'm':
                morse = '--'
                self.morse_code.append(morse)
            elif letter == 'n':
                morse = '-.'
                self.morse_code.append(morse)
            elif letter == 'o':
                morse = '---'
                self.morse_code.append(morse)
            elif letter == 'p':
                morse = '.--.'
                self.morse_code.append(morse)
            elif letter == 'q':
                morse = '--.-'
                self.morse_code.append(morse)
            elif letter == 'r':
                morse = '.-.'
                self.morse_code.append(morse)
            elif letter == 's':
                morse = '...'
                self.morse_code.append(morse)
            elif letter == 't':
                morse = '-'
                self.morse_code.append(morse)
            elif letter == 'u':
                morse = '..-'
                self.morse_code.append(morse)
            elif letter == 'v':
                morse = '...-'
                self.morse_code.append(morse)
            elif letter == 'w':
                morse = '.--'
                self.morse_code.append(morse)
            elif letter == 'x':
                morse = '-..-'
                self.morse_code.append(morse)
            elif letter == 'y':
                morse = '-.--'
                self.morse_code.append(morse)
            elif letter == 'z':
                morse = '--..'
                self.morse_code.append(morse)
            elif letter == '1':
                morse = '.----'
                self.morse_code.append(morse)
            elif letter == '2':
                morse = '..---'
                self.morse_code.append(morse)
            elif letter == '3':
                morse = '...--'
                self.morse_code.append(morse)
            elif letter == '4':
                morse = '....-'
                self.morse_code.append(morse)
            elif letter == '5':
                morse = '.....'
                self.morse_code.append(morse)
            elif letter == '6':
                morse = '-....'
                self.morse_code.append(morse)
            elif letter == '7':
                morse = '--...'
                self.morse_code.append(morse)
            elif letter == '8':
                morse = '---..'
                self.morse_code.append(morse)
            elif letter == '9':
                morse = '----.'
                self.morse_code.append(morse)
            elif letter == '0':
                morse = '-----'
                self.morse_code.append(morse)

        complete_code = ' '.join(self.morse_code)

        self.letters = []

        return complete_code






