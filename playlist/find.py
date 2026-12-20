



from add import main_list


def find_song(song_name: str):

    for song in main_list:

        if song["song name"] == song_name:

            print("song found")
            print("--------------------")
            print("song name:", song["song name"])
            print("singer:", song["singer"])
            print("style:", song["style"])
            print("album:", song["album"])

            return

    print("song not found")