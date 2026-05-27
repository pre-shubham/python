emoji_map_fun = {
    "love": "❤️",
    "happy": "😁",
    "code": "🧑‍💻",
    "tea": "☕",
    "music": "🔊",
    "food": "🍑"
}

message = input("Enter the message: ")

update_message = []

for word in message.split():
    clean = word.lower().strip('.,/?:')
    emoji = emoji_map_fun.get(clean, "")
    if emoji:
        update_message.append(f"{word} {emoji}")
    else:
        update_message.append(word)

updated_message = " ".join(update_message)

print("\n Enhanced message \n")
print(updated_message)