import datetime
name = input("what's your name ? ").strip()
age = input("How old are you ? ").strip()
profession = input("what are your profession ? ").strip()


intro = f"Hello my name is {name}. i am {age} years old. my profession is {profession} engineer. "
current_data =  datetime.date.today().isoformat()

intro += f"\n Logged on {current_data}"

border = "*" * 80

final_output = f"{border}\n{intro}\n{border}"

print(final_output)