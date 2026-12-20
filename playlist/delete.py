



from add import main_list


def delete_song(song_name: str):

    global main_list

    for song in main_list:

        if song["song name"] == song_name:

            print(song)

            q1 = input("delete? (yes/no): ")

            match q1:

                case "yes":
                    main_list.remove(song)
                    print("song deleted successfully")

                case "no":
                    print("ok")

                case _:
                    print("invalid choice")

            return

    print("song not found")