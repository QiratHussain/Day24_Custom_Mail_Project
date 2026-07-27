with open("invited_names.txt") as invited_names:
    names= invited_names.readlines()

with open ("letter_start.txt") as letter_contents:
    letter_text= letter_contents.read()
    for name in names:
        stripped_name= name.strip()
        
        with open(f"Letter_for_{stripped_name}.docx ",mode='w') as complete_letter:
            new_letter=letter_text.replace("[name]", stripped_name)
            print(new_letter)
            # complete_letter.write(letter_text)