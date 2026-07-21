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

with  open('data/results.csv','w') as results:




    for i,ln in enumerate(data_lines):
        attending = 0
        name = get_name_from_df(ln)
        guess = get_RSVP_guess_from_df(ln)
        attendig = get_attending(ln)
        # print(i, name, attending)
        if attendig:
            No_attending += 1
            fun_fact = fun_facts[i % fun_facts_n].rstrip().replace(',','§§§')
            colour = get_colour_guess_from_df(ln).capitalize()
            temp = get_temp_guess_from_df(ln)
            attending = 1

            print(No_attending, name)

        else:
            fun_fact = ''
            colour = ''
            temp = ''
            

        result = str(attending) + ',' + name + ',' + fun_fact + ',' + colour + ',' + temp + '\n'
        # print(i, name)
        if attendig: results.write(result) 

    guest_order.close()
