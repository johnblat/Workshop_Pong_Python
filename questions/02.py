from pyray import *

screen_size = 720

#
# Do the following:
# - Draw a "paddle" on the left side of the screen:
#    - The paddle should be represented with a rectangle of the following dimensions: 20 width x 100 height
#    - The paddle's starting position should be centered vertically
#    - The paddle should have 10 pixel padding from the leftmost side of the screen
#    - Make the paddle whatever color you want
#
# - Move the paddle with the W and S keys for up and down movement respectively (we will reserve the Up and Down Keyboard keys for the right-side paddle)
#    - The paddle should move up and down at a reasonable speed so its not too fast and not too slow
#     the paddle ends up being positioned correctly
#
# Run "python python/answers/02.py" in the terminal to see the result

def main():
    init_window(720, 720, "Pong")
    set_target_fps(60)

    while not window_should_close():
        begin_drawing()
        clear_background(GRAY)

        draw_line(0, int(screen_size/2), screen_size, int(screen_size/2), LIGHTGRAY)

        end_drawing()

    close_window()

if __name__ == "__main__":
    main()
