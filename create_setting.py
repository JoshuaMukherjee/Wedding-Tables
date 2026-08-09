from PIL import Image
from PIL import ImageFont
from PIL import ImageDraw 
import PIL

import textwrap
import string

PRINTABLE = set(string.printable)
MAX_LINE = 35

MAX_W_scale = 0.6
W_OFFSET = 30

PADDING = 90


SAGE_GREEN = (40, 80, 64)
DARK_ORANGE = (111,34,19)

FONT = "./System/Library/Fonts/Supplemental/Georgia Italic.ttf"

def draw_name(img,draw, name, height):
    imgW, imgH = img.size
    
    w = 100000
    h = 100000
    size= 400
    while w > 0.7 * imgW:
        font = ImageFont.truetype(FONT, size)
        _, _, w, h =  draw.textbbox((0, 0), name, font=font)
        size *= 0.95
        size = int(size)
        if size <=0:
            size = 1
            break
        
    font = ImageFont.truetype(FONT, size)
    draw.text(((imgW-w)/2 + 15, height), name, font=font, fill=SAGE_GREEN)

    return w,h


def draw_fact(img,draw, fact, height):

    imgW, imgH = img.size

    max_line = MAX_LINE
    fact = textwrap.wrap(fact, max_line, break_long_words=False)
    fact = '\n'.join(fact)
    fact = fact.replace('§§§', ',')

    fact = 'Fun Fact! ' + fact
    
    w = 100000
    h = 100000
    size= 400
    while w > MAX_W_scale * imgW or h > 500:
        font = ImageFont.truetype(FONT, size)
        _, _, w, h =  draw.textbbox((0, 0), fact, font=font)
        size *= 0.95
        size = int(size)
        if size <= 0:
            size = 1
            break
        
    font = ImageFont.truetype(FONT, size)
    draw.text(((imgW - (MAX_W_scale * imgW)) // 2 + W_OFFSET , height), fact, font=font, fill=DARK_ORANGE)

    return w,h
    
def draw_RSVPS(img,draw, guess, real, height):

    guess = guess.replace('§§§', ',')
    guess = ''.join(filter(lambda x: x in PRINTABLE, guess)).rstrip()


    if real != '??':
        try:
            int(guess)
            message = f'We asked you \"Guess how many people have RSVP-ed before you\", you said: {guess}, and you really RSVPed after {int(real) - 1} people'
            if int(guess) == int(real)-1:
                message += '! Wow you got it right!'
        except ValueError:
            message = f'We asked you \"Guess how many people have RSVP-ed before you\", you said: "{guess}" (not a number but ok...), and you really RSVPed after {int(real) - 1} people'
    else:
        message = f'We asked you \"Guess how many people have RSVP-ed before you\", you said: \"{guess}\", but WithJoy didn\'t tell us when you RSVP-ed so we dont know if you\'re right! Sorry about that!'

    max_line = MAX_LINE
    message = textwrap.wrap(message, max_line, break_long_words=False)
    message = '\n'.join(message)


    imgW, imgH = img.size

    w = 100000
    h = 100000
    size= 400
    while w > MAX_W_scale  * imgW or h > 500: 
        font = ImageFont.truetype(FONT, size)
        _, _, w, h =  draw.textbbox((0, 0), message, font=font)
        size *= 0.95
        size = int(size)
        if size <= 0:
            size = 1
            break
              
    font = ImageFont.truetype(FONT, size)
    draw.text(((imgW - (MAX_W_scale * imgW)) // 2 + W_OFFSET, height), message, font=font, fill=DARK_ORANGE)

    return w,h


def draw_colour(img,draw, colour, height):

    colour = colour.replace('§§§', ',')
    colour = ''.join(filter(lambda x: x in PRINTABLE, colour)).rstrip()

    message = f'We asked what colour you thought you\'d wear and you said \"{colour}\". Were you right?'


    max_line = MAX_LINE
    message = textwrap.wrap(message, max_line, break_long_words=False)
    message = '\n'.join(message)


    imgW, imgH = img.size

    w = 100000
    h = 100000
    size= 400
    while w > MAX_W_scale * imgW or h > 500:
        font = ImageFont.truetype(FONT, size)
        _, _, w, h =  draw.textbbox((0, 0), message, font=font)
        size *= 0.95
        size = int(size)
        if size <= 0:
            size = 1
            break
        
        
    font = ImageFont.truetype(FONT, size)
    draw.text(((imgW - (MAX_W_scale * imgW)) // 2 + W_OFFSET, height), message, font=font, fill=DARK_ORANGE)

    return w,h


def draw_temperature(img,draw, temp, height):

    temp = temp.replace('§§§', ',')
    temp = ''.join(filter(lambda x: x in PRINTABLE, temp)).rstrip()

    message = f'We asked you to guess the temperature at 1pm on the wedding day in Mayfair, you said \"{temp}\", the answer will be announced later!'


    max_line = MAX_LINE
    message = textwrap.wrap(message, max_line, break_long_words=False)
    message = '\n'.join(message)


    imgW, imgH = img.size

    w = 100000
    h = 100000
    size= 400
    while w > MAX_W_scale * imgW or h > 500:
        font = ImageFont.truetype(FONT, size)
        _, _, w, h =  draw.textbbox((0, 0), message, font=font)
        size *= 0.95
        size = int(size)
        if size <= 0:
            size = 1
            break
        
        
    font = ImageFont.truetype(FONT, size)
    draw.text(((imgW - (MAX_W_scale * imgW)) // 2 + W_OFFSET, height), message, font=font, fill=DARK_ORANGE)

    return w,h

def draw_sorry(img,draw, height):

    message = f'We didn\'t get an RSVP from you so we don\'t have fun data sorry!'


    max_line = MAX_LINE
    message = textwrap.wrap(message, max_line, break_long_words=False)
    message = '\n'.join(message)


    imgW, imgH = img.size

    w = 100000
    h = 100000
    size= 400
    while w > MAX_W_scale * imgW or h > 500:
        font = ImageFont.truetype(FONT, size)
        _, _, w, h =  draw.textbbox((0, 0), message, font=font)
        size *= 0.95
        size = int(size)
        if size <= 0:
            size = 1
            break
        
        
    font = ImageFont.truetype(FONT, size)
    draw.text(((imgW - (MAX_W_scale * imgW)) // 2 + W_OFFSET, height), message, font=font, fill=DARK_ORANGE)

    return w,h

with open('data/results.csv') as results:
    for line in results.readlines():

        problem = 0
        try:
            i, name, fact, colour, temperature, rsvp_guess = line.rstrip().split(',')
        except ValueError as e:
            print(line, e)
            problem = 1
            i, name = line.rstrip().split(',')

        print(i, end='\r')

        img = Image.open("data/imgs/TablePlacementBG.png")
        draw = ImageDraw.Draw(img)

        height = 500

        imgW, imgH = img.size

        _, name_h = draw_name(img, draw, name, height)
        height += name_h + PADDING
        if not problem:
            _, RSVP_h = draw_RSVPS(img, draw, rsvp_guess, i, height)
            height += RSVP_h + PADDING
            _, colour_h = draw_colour(img, draw, colour, height)
            height += colour_h + PADDING
            _, temp_h = draw_temperature(img, draw, temperature, height)
            height += temp_h + PADDING        
        else:
            _, sorry_h = draw_sorry(img, draw, height)
            height += sorry_h + PADDING     


        _, fact_h = draw_fact(img, draw, fact, height)
        height += fact_h + PADDING
        

        if height * 0.7 < imgH:
        
            img.save(f'./data/outputs/{name}.jpg')
        else:
            print(name)

        # if int(i) >= 3:
            # exit()

