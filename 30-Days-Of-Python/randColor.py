#generates color codes in hexadecimal and RGB

import random
import os

RED = "\033[31m"
RESET = "\033[0m"

def checkColorterm():
    if not os.environ.get("COLORTERM", "").lower():
        print(f"{RED}Note: Your terminal does not support 24-bit colors.")
        print(f"Switch or upgrade your terminal.{RESET}")
        print('-'*50)
    
def randHexColor():
    r = random.randrange(256)
    g = random.randrange(256)
    b = random.randrange(256)
    
    return f"#{r:02x}{g:02x}{b:02x}"

def hex2RGB(h):
    cleanHex = h.lstrip("#")
    r = int(cleanHex[0:2], 16)
    g = int(cleanHex[2:4], 16)
    b = int(cleanHex[4:6], 16)

    return (r, g, b)

def formatColor(txt, r, g, b):
    return f"\033[38;2;{r};{g};{b}m{txt}\033[0m"

def ui():
    print("")
    print('='*50)
    print(f"{'Color Generator':^50}")
    print('='*50)
    print("")
    print('-'*50)
    qty = int(input("How many colors you want: "))
    print('-'*50)
    checkColorterm()
    
    for _ in range(qty):
        randHex = randHexColor() 
        randRGB = hex2RGB(randHex)
        randRGBTxt = f"{randRGB[0]}, {randRGB[1]}, {randRGB[2]}"
        
        rgbText = formatColor(randRGBTxt, randRGB[0], randRGB[1], randRGB[2])
        hexText = formatColor(randHex, randRGB[0], randRGB[1], randRGB[2])

        print(f'HEX: {hexText}, RBG: {rgbText}')
    
    print('-'*50)
    print()
ui()