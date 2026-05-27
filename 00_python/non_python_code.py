def make_chai():
    if not kettle_has_water():
        fill_kettle()
        pluge_in_kettle()
        boil_water()
        if not is_cup_clean():
            wash__cup()
        add_to_cup("tea_leaves")
        add_to_cup("sugar")
        pour("boiled water")
        stir("cup")
        serve("chai")


make_chai()
