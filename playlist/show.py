



from add import main_list


def show():

    print("playlist:")

    if len(main_list) == 0:
        print("playlist is empty")

    else:
        for song in main_list:
            print("--------------------")
            print("song name:", song["song name"])
            print("singer:", song["singer"])
            print("style:", song["style"])
            print("album:", song["album"])