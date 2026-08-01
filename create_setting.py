from PIL import Image
from PIL import ImageFont
from PIL import ImageDraw 
import PIL

import textwrap
import string

PRINTABLE = set(string.printable)



FONT = "./System/Library/Fonts/Optima.ttc"

def draw_name(img,draw, name):
    imgW, imgH = img.size
    
    w = 100000
    size= 400
    while w > 0.6 * imgW:
        font = ImageFont.truetype(FONT, size)
        _, _, w, h =  draw.textbbox((0, 0), name, font=font)
        size -= 10
        
    font = ImageFont.truetype(FONT, size)
    draw.text(((imgW-w)/2 + 15, 500), name, font=font, fill=(0,0,0))


def draw_fact(img,draw, fact):

    imgW, imgH = img.size

    max_line = 30
    fact = textwrap.wrap(fact, max_line, break_long_words=False)
    fact = '\n'.join(fact)
    fact = fact.replace('§§§', ',')
    
    w = 100000
    size= 400
    while w > 0.6 * imgW:
        font = ImageFont.truetype(FONT, size)
        _, _, w, h =  draw.textbbox((0, 0), fact, font=font)
        size -= 10
        
    font = ImageFont.truetype(FONT, size)
    draw.text(((imgW-w)/2 + 15, 2000), fact, font=font, fill=(0,0,0))
    
def draw_RSVPS(img,draw, guess, real):

    guess = guess.replace('§§§', ',')
    guess = ''.join(filter(lambda x: x in PRINTABLE, guess)).rstrip()

    try:
        int(guess)
        message = f'When guessing your RSVP position you said: {guess}, and you really RSVPed after {int(real) - 1} people'
    except ValueError:
        message = f'When guessing your RSVP position you said: "{guess}" (not a number but ok...), and you really RSVPed after {int(real) - 1} people'


    max_line = 30
    message = textwrap.wrap(message, max_line, break_long_words=False)
    message = '\n'.join(message)


    imgW, imgH = img.size

    w = 100000
    size= 400
    while w > 0.6 * imgW:
        font = ImageFont.truetype(FONT, size)
        _, _, w, h =  draw.textbbox((0, 0), message, font=font)
        size -= 10
        
    font = ImageFont.truetype(FONT, size)
    draw.text(((imgW-w)/2 + 15, 1000), message, font=font, fill=(0,0,0))

with open('data/results.csv') as results:
    for line in results.readlines():
        i, name, fact, colour, temperature, rsvp_guess = line.rstrip().split(',')
        print(i, end='\r')

        img = Image.open("data/imgs/TablePlacementBG.png")
        draw = ImageDraw.Draw(img)

        draw_name(img, draw, name)
        draw_RSVPS(img, draw, rsvp_guess, i)
        draw_fact(img, draw, fact)

        








        img.save(f'./data/outputs/{name}.jpg')

        if int(i) >= 3:
            exit()

