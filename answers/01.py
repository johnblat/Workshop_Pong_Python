from pyray import *

screen_size = 720

def main():
    init_window(720, 720, "Pong")
    set_target_fps(60)

    while not window_should_close():
        begin_drawing()
        clear_background(GRAY)
        end_drawing()
    close_window()

if __name__ == "__main__":
    main()
