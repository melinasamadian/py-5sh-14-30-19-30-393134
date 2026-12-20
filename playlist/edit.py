



from add import main_list


def edit_song(song_name: str):

    for song in main_list:

        if song["song name"] == song_name:

            print("song found")

            song["song name"] = input("enter new song name: ")
            song["singer"] = input("enter new singer name: ")
            song["style"] = input("enter new style: ")
            song["album"] = input("enter new album: ")

            print("song edited successfully")
            print(song)

            return

    print("song not found")