message = input()

expansions = {
    "brb": "be right back",
    "gtg": "got to go",
    "lol": "laugh out loud",
    "omw": "on my way"
    }

words = message.split()

expanded_message = ""

for word in words:
    if word in expansions:
        expanded_message += expansions[word] + " "
    else:
        expanded_message += word + " "

print(expanded_message)