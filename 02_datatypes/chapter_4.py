                    #boolean

is_boiing = True
stri_count = 5
total_action = stri_count + is_boiing #upcasting
print(f"total action: {total_action}")


milk_present = 0    #no milk
print(f"Is there milk ? {bool(milk_present)}")

                  # AND
water_hot = True
tea_added = True
can_server = water_hot and tea_added
print(f"can serve chai ? {can_server}")

                #OR

water_hot = False
tea_added = True
can_server = water_hot or tea_added
print(f"can serve chai ? {can_server}")

