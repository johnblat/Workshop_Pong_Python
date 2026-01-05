from pyray import *
import math

#
# Now make a main menu.
# And when the player hits enter it starts the game
# Hitting Enter in the game also makes it exit to the
# Main menu (will make more sophisticated later)
# Make sure that when you enter the game each time, it resets
# the game data to some initial state (like scores being zeroes and paddles being centered)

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
    p1_score = 0

    p2_paddle = Rectangle(
        screen_size - paddle_padding - paddle_width, 
        screen_size / 2 - paddle_height/2,
        paddle_width,
        paddle_height
    )
    p2_score = 0

    ball_size = 20
    ball = Rectangle(
        screen_size/2,
        screen_size / 2 - ball_size/2,
        ball_size, 
        ball_size
    )
    
    ball_speed = 10.0

    ball_direction_x = 1.0
    ball_direction_y = 0.0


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
        

        ball_velocity_x = ball_direction_x*ball_speed
        ball_velocity_y = ball_direction_y*ball_speed

        ball.x += ball_velocity_x
        ball.y += ball_velocity_y

        ball_top_y = ball.y
        ball_bottom_y = ball.y + ball.height
        is_ball_top_out_of_bounds = ball_top_y < screen_top_y
        if is_ball_top_out_of_bounds:
            ball.y = 0
            ball_direction_y = -ball_direction_y
        
        is_ball_bottom_out_of_bounds = ball_bottom_y > screen_bottom_y
        if is_ball_bottom_out_of_bounds:
            ball.y = screen_bottom_y - ball.height
            ball_direction_y = -ball_direction_y
        

        ball_left_x = ball.x
        ball_right_x = ball.x + ball.width
        
        went_in_p1_goal = ball_right_x < 0 # check the right side instead of left side of ball because we want to know if the ball is competely outside of the screen
        if went_in_p1_goal:
            ball.x = screen_size/2
            ball.y = screen_size/2
            ball_direction_x = -ball_direction_x
            ball_direction_y = 0
            p2_score += 1
        
        went_in_p2_goal = ball_left_x > screen_size # check the right side instead of left side of ball because we want to know if the ball is competely outside of the screen
        if went_in_p2_goal:
            ball.x = screen_size/2
            ball.y = screen_size/2
            ball_direction_x = -ball_direction_x
            ball_direction_y = 0

            p1_score += 1
        

        if check_collision_recs(p1_paddle, ball):
            collision_rect = get_collision_rec(p1_paddle, ball) 
            collision_rect_mid_y = collision_rect.y + collision_rect.height/2
            relative_intersect_y = p1_paddle.y + (p1_paddle.height/2) - collision_rect_mid_y
            normalized_intersect_y = relative_intersect_y / (p1_paddle.height/2)
            bounce_angle = normalized_intersect_y * (5*3.14/12)
            ball_direction_x = math.cos(bounce_angle)
            ball_direction_y = -math.sin(bounce_angle)

            ball.x = p1_paddle.x + p1_paddle.width
        

        if check_collision_recs(p2_paddle, ball):
            collision_rect = get_collision_rec(p2_paddle, ball) 
            collision_rect_mid_y = collision_rect.y + collision_rect.height/2
            relative_intersect_y = p2_paddle.y + (p2_paddle.height/2) - collision_rect_mid_y
            normalized_intersect_y = relative_intersect_y / (p2_paddle.height/2)
            bounce_angle = normalized_intersect_y * (5*3.14/12)
            ball_direction_x = -math.cos(bounce_angle)
            ball_direction_y = -math.sin(bounce_angle)

            ball.x = p2_paddle.x - ball.width
        
        
        # --- start doing draw commands
        begin_drawing()
        clear_background(GRAY)
        
        net_line_start = Vector2(screen_size/2, 0)
        net_line_end = Vector2(screen_size/2, screen_size)
        draw_line_ex(net_line_start, net_line_end, 10, LIGHTGRAY)

        # DrawText -> draw_text
        draw_text(str(p1_score), 20, 0, 40, LIGHTGRAY)
        p2_score_text = str(p2_score)
        p2_score_text_width = measure_text(p2_score_text, 40)
        draw_text(p2_score_text, int(screen_size - 20 - p2_score_text_width), 0, 40, LIGHTGRAY)

        draw_rectangle_rec(p1_paddle, WHITE)
        draw_rectangle_rec(p2_paddle, WHITE)
        draw_rectangle_rec(ball, WHITE)


        end_drawing()
        
        # Frame End

    close_window()

if __name__ == "__main__":
    main()
