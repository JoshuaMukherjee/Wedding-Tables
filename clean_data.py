from io import TextIOWrapper
from pandas import DataFrame


def extract_all_emails(data:TextIOWrapper):
    emails = []
    for line in data.readlines():
        if '@' in line:
            emails.append(line.rstrip())

    return emails

#THIS DOESNT FIND EVERYONE
def get_info_from_email(emails:list[str], df:DataFrame) -> list[DataFrame]:
    
    lines = []
    seen = []

    for email in emails:
        if email in seen:
            print(email)
            exit()
        seen.append(email)
        try:
            line = df.loc[df['email'] == email]
            lines.append(line)
        except KeyError:
            print(f'Email Not found, {email}')

    return lines


def get_name_from_df(df_line:DataFrame):
    return df_line['first name'].values[0] + ' ' + df_line['last name'].values[0]

def get_RSVP_guess_from_df(df_line:DataFrame):
    guess = df_line['guess how many people have rsvp-ed before you'].values[0]
    return guess

def get_colour_guess_from_df(df_line:DataFrame):
    return df_line['what colour do you think you\'ll wear? (entirely non-binding and for our own fun)'].values[0]

def get_temp_guess_from_df(df_line:DataFrame):
    return df_line['guess the temperature at 1pm on the wedding day in mayfair'].values[0]

def get_attending(df_line:DataFrame):
    return df_line['rsvp'].values[0] == 'Joyfully Accept'