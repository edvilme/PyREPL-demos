## This text will be shown at the start of the ASCII art display
from pyfiglet import Figlet
f = Figlet(font='slant')

START_TEXT = "PyCascades 2027!"
print(f.renderText(START_TEXT))
