with open("invited_names.txt") as invited_names:
    names= invited_names.readlines()
    print(names)
with open ("letter_start.txt") as letter_contents:
    letter_text= letter_contents.read()