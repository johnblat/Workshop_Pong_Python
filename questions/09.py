from pyray import *

#
#
#
# I'm going to include notes about logic for how the ball should
# actually be bouncing off the paddle.
#
# Essentially:
# If the ball hits the center of the paddle -> 
#	ball bounces away at 0 degrees
# If the ball hits the top of the paddle ->
#	ball boucnes away at 75 degrees
# If the ball hits the bottom of the paddle ->
#	ball bounces away at -75 degrees
# If the ball hits anywhere in between the top and
# bottom of the paddle ->
#	the ball's bounce angle should be calculated by taking some
# degree between -75 and 75, with 0 being the middle of the 
# paddle as described above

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
        screen_size/2,
        screen_size / 2 - ball_size/2,
        ball_size, 
        ball_size
    )
    ball_velocity_x = -5.0
    ball_velocity_y = 5.0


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
        

        ball.y += ball_velocity_y
        ball.x += ball_velocity_x

        ball_top_y = ball.y
        ball_bottom_y = ball.y + ball.height
        is_ball_top_out_of_bounds = ball_top_y < screen_top_y
        if is_ball_top_out_of_bounds:
            ball.y = 0
            ball_velocity_y = -ball_velocity_y
        
        is_ball_bottom_out_of_bounds = ball_bottom_y > screen_bottom_y
        if is_ball_bottom_out_of_bounds:
            ball.y = screen_bottom_y - ball.height
            ball_velocity_y = -ball_velocity_y
        

        ball_left_x = ball.x
        ball_right_x = ball.x + ball.width
        is_ball_completely_out_of_left_bounds = ball_right_x < 0 # check the right side instead of left side of ball because we want to know if the ball is competely outside of the screen
        if is_ball_completely_out_of_left_bounds:
            ball.x = screen_size/2
        
        is_ball_completely_out_of_right_bounds = ball_left_x > screen_size # check the right side instead of left side of ball because we want to know if the ball is competely outside of the screen
        if is_ball_completely_out_of_right_bounds:
            ball.x = screen_size/2
        

        if check_collision_recs(p1_paddle, ball):
            ball_velocity_x = -ball_velocity_x
            ball.x = p1_paddle.x + p1_paddle.width
        

        if check_collision_recs(p2_paddle, ball):
            ball_velocity_x = -ball_velocity_x
            ball.x = p2_paddle.x - ball.width
        
        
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
