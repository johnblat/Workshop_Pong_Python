from pyray import *

#
#
# Now add some logic so that the paddle cannot move out of the screen boundaries
#
#

screen_size = 720

def main():
    paddle_padding = 10.0
    paddle_width = 20.0
    paddle_height = 100.0
    
    # I just put 0 here to represent that 0 is the left-most side and we are starting the paddle x to have some padding from that side 
    paddle = Rectangle(
        0 + paddle_padding, 
        screen_size / 2 - paddle_height/2,
        paddle_width,
        paddle_height
    )

    init_window(720, 720, "Pong")
    set_target_fps(60)

    while not window_should_close():
        # Frame Start

        # --- update gameplay / inputs
        if is_key_down(KEY_W):
            paddle.y -= 20
        
        if is_key_down(KEY_S):
            paddle.y += 20
        

        # --- start doing draw commands
        begin_drawing()
        clear_background(GRAY)
        draw_line(0, int(screen_size/2), screen_size, int(screen_size/2), LIGHTGRAY)

        draw_rectangle_rec(paddle, WHITE)
        end_drawing()
        
        # Frame End

    close_window()

if __name__ == "__main__":
    main()
