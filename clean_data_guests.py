import pandas as pd

from clean_data import *

guest_list = pd.read_csv('data/guest-list.csv')
guest_order = open('data/GuestOrder.txt')
fun_facts = open('data/fun-facts.txt').readlines()
fun_facts_n = len(fun_facts)

emails = extract_all_emails(guest_order)

data_lines = get_info_from_email(emails, guest_list)

attending = 0
No_attending = 0

names_found = []

with  open('data/results.csv','w') as results:
    for i,ln in enumerate(data_lines):
        attending = 0
        name = get_name_from_df(ln).replace(',','§§§')
        guess = get_RSVP_guess_from_df(ln)
        if type(guess) == str:
            guess = guess.replace(',','§§§')
        attending = get_attending(ln)
        
        if attending:
            No_attending += 1
            fun_fact = fun_facts[i % fun_facts_n].rstrip().replace(',','§§§')
            colour = get_colour_guess_from_df(ln).capitalize().replace(',','§§§')
            temp = get_temp_guess_from_df(ln).replace(',','§§§')
            attending = 1

            simple = 1
            try:
                float(temp)
            except ValueError:
                simple = 0

            names_found.append(name)

            print(No_attending, name, colour, temp, guess, simple)

        else:
            fun_fact = ''
            colour = ''
            temp = ''
            

        result =   str(No_attending) + ',' + name + ',' + fun_fact + ',' + colour + ',' + temp + ',' + str(guess) + '\n'
        # print(i, name)
        if attending: results.write(result) 

    found = No_attending
    for n1,n2,rsvp in  zip(guest_list['first name'], guest_list['last name'], guest_list['rsvp']):
        name = n1 + ' ' + n2
        if name not in names_found and rsvp == 'Joyfully Accept':
            found += 1
            print(-1*found,name)
            results.write(str(found) + ',' + name + '\n') 
            


    
    guest_order.close()
