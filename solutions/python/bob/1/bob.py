def response(hey_bob):
    if (hey_bob.strip()).endswith("?"):
        if hey_bob.isupper()==True:
            return "Calm down, I know what I'm doing!"
        else:
            return "Sure."
    elif hey_bob.isupper()==True:
        return "Whoa, chill out!"
    elif hey_bob.isspace()==True or len(hey_bob)==0:
        return "Fine. Be that way!"
    else:
        return "Whatever."
