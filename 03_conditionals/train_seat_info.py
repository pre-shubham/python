seat_type = input("Enter seat type(sleeper/AC/general/luxury) ").lower()


# match keyword   alternate of if else


match seat_type:
    case "sleeper":
        print("sleeper - No AC, beds available")
    case "ac":
         print("AC - Air condition, comfy ride")
    case "general":
         print("sleeper - cheapest optin, no reservation")
    case "luxury":
           print("luxury - premium seat with meals ")
    case _:
          print("Invalid seat type")
