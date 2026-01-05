from pyray import *

# Add a second paddle for player 2
#
# Make it behave the same as player 1's paddle except that it is controlled with the 
# Up and Down on the keyboard instead of W and S
#
# This paddle should be placed on the right-most side with the same padding that player 1 has. 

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
        
        screen_top_y = 0
        is_paddle_out_of_top_screen_bounds = paddle.y < screen_top_y 
        if is_paddle_out_of_top_screen_bounds:
            paddle.y = 0
        

        screen_bottom_y = screen_size
        is_paddle_out_of_bottom_screen_bounds = paddle.y + paddle.height > screen_bottom_y 
        if is_paddle_out_of_bottom_screen_bounds:
            paddle.y = screen_bottom_y - paddle.height
        

        # --- start doing draw commands
        begin_drawing()
        clear_background(GRAY)

        draw_rectangle_rec(paddle, WHITE)
        end_drawing()
        
        # Frame End

    close_window()

if __name__ == "__main__":
    main()
