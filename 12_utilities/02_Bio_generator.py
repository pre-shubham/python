name = input('Enter your name: ').strip()
profession = input('Enter your profession: ').strip()
passion = input('Enter your passion in one line: ').strip()
emoji = input('Enter your favourite emoji: ').strip()
website = input('Enter your website: ').strip()


print("\nchoose your style: ")
print("1. simple line")
print("2. vertical fair")
print("3. emoji sandwich")

style = input("Enter 1, 2, or 3: ").strip()

def bio_generate(style):
    if style == "1":
        return f"{emoji} {name} | {profession} \n❤️ {passion} \n {website}"
    elif style == "2":
        return f"{emoji} {name} \n {profession}😊 \n {passion} \n{website}😁"
    elif style == "3":
        return f"{emoji*3}\n {name} - {profession} \n {passion} \n{website}\n {emoji}"


bio = bio_generate(style)

print("\n your styles bio:\n")
print("*" * 50)
print(bio)
print("*" * 50)


save = input("Do you want to save the bio in .txt file ? (y/n)").lower()

if save == 'y':
    filename = f"{name.lower().replace(' ', '_')}_bio.txt"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(bio)
    print("File saved")

