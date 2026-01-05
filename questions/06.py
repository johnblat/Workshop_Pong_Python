from pyray import *

#
#
# Now make the ball move from the bottom of the screen to the top of the screen automatically.
# Make the ball "bounce" back and forth from the top to the bottom.
# 
# You can modify the speed to make it faster or slower - whatever is easier for you to debug and get it working

screen_size = 720

def main():
    paddle_padding = 10.0
    paddle_width = 20.0
    paddle_height = 100.0
    
    p1_paddle = Rectangle(
        paddle_padding, 
        screen_size / 2 - paddle_height/2,
        paddle_width,
        paddle_height
    )

    p2_paddle = Rectangle(
        screen_size - paddle_padding - paddle_width, 
        screen_size / 2 - paddle_height/2,
        paddle_width,
        paddle_height
    )

    ball_size = 20
    ball = Rectangle(
        0,
        screen_size / 2 - ball_size/2,
        ball_size, 
        ball_size
    )
    ball_speed = 2.0


    init_window(720, 720, "Pong")
    set_target_fps(60)

    while not window_should_close():
        # Frame Start

        # --- update  inputs
        
        if is_key_down(KEY_W):
            p1_paddle.y -= 20
        
        if is_key_down(KEY_S):
            p1_paddle.y += 20
        
        if is_key_down(KEY_UP):
            p2_paddle.y -= 20
        
        if is_key_down(KEY_DOWN):
            p2_paddle.y += 20
        

        screen_top_y = 0
        screen_bottom_y = screen_size

        is_p1_out_of_top_screen_bounds = p1_paddle.y < screen_top_y 
        if is_p1_out_of_top_screen_bounds:
            p1_paddle.y = 0
        

        is_p1_out_of_bottom_screen_bounds = p1_paddle.y + p1_paddle.height > screen_bottom_y 
        if is_p1_out_of_bottom_screen_bounds:
            p1_paddle.y = screen_bottom_y - p1_paddle.height
        
        is_p2_out_of_top_screen_bounds = p2_paddle.y < screen_top_y 
        if is_p2_out_of_top_screen_bounds:
            p2_paddle.y = 0
        

        is_p2_out_of_bottom_screen_bounds = p2_paddle.y + p2_paddle.height > screen_bottom_y 
        if is_p2_out_of_bottom_screen_bounds:
            p2_paddle.y = screen_bottom_y - p2_paddle.height
        

        ball.x += ball_speed

        # --- start doing draw commands
        begin_drawing()
        clear_background(GRAY)

        draw_rectangle_rec(p1_paddle, WHITE)
        draw_rectangle_rec(p2_paddle, WHITE)
        draw_rectangle_rec(ball, PINK)

        end_drawing()
        
        # Frame End

    close_window()

if __name__ == "__main__":
    main()
