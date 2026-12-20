



from add import add_song
from show import show
from delete import delete_song
from find import find_song
from edit import edit_song


while True:

    command = input("1.add  2.show  3.delete  4.find  5.edit  6.exit: ")

    match command:

        case "1":

            song_name = input("enter a song: ")
            singer = input("enter singers name: ")
            style = input("enter the song style: ")
            album = input("album: ")

            add_song(song_name, singer, style, album)

        case "2":

            show()

        case "3":

            music_name = input("what's the name of the music: ")
            delete_song(music_name)

        case "4":

            music_name = input("enter song name: ")
            find_song(music_name)

        case "5":

            music_name = input("enter song name: ")
            edit_song(music_name)

        case "6":

            print("bye!")
            break

        case _:

            print("invalid choice")