



main_list = []


def add_song(song_name: str, singer: str, style: str, album: str):

    global main_list

    song_info = {
        "song name": song_name,
        "singer": singer,
        "style": style,
        "album": album
    }

    main_list.append(song_info)

    print("song added successfully")
    print(main_list)