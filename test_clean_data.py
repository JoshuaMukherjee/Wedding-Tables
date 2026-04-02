import pandas as pd

from clean_data import *

guest_list = pd.read_csv('data/test/guest-list-test.csv')
guest_order = open('data/test/test.txt')
fun_facts = open('data/fun-facts.txt').readlines()
fun_facts_n = len(fun_facts)


emails = extract_all_emails(guest_order)

data_lines = get_info_from_email(emails, guest_list)
for i,ln in enumerate(data_lines):
    name = get_name_from_df(ln)
    guess = get_RSVP_guess_from_df(ln)
    fun_fact = fun_facts[i % fun_facts_n].rstrip()
    colour = get_colour_guess_from_df(ln).capitalize()
    temp = get_temp_guess_from_df(ln)
     

    print(i + 1, name, guess, colour, temp)


guest_order.close()
