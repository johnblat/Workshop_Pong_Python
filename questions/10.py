from pyray import *
import math

# Some finishing touches on the playfield design.
# 
# Do the following:
# - Track the p1 and p2 score somehow
# - Reset the ball to something sensible when one player gets a goal
# - Display the score for each player on their side of the board
# - Draw a Line down the middle of the playfield like its the net of a tennis court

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
        paddle_height,
    )

    ball_size = 20
    ball = Rectangle(
        screen_size/2,
        screen_size / 2 - ball_size/2,
        ball_size, 
        ball_size,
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
        is_ball_completely_out_of_left_bounds = ball_right_x < 0 # check the right side instead of left side of ball because we want to know if the ball is competely outside of the screen
        if is_ball_completely_out_of_left_bounds:
            ball.x = screen_size/2
        
        is_ball_completely_out_of_right_bounds = ball_left_x > screen_size # check the right side instead of left side of ball because we want to know if the ball is competely outside of the screen
        if is_ball_completely_out_of_right_bounds:
            ball.x = screen_size/2
        

        """
        collides_with_paddle := rl.CheckCollisionRecs(paddle, ball)
        if collides_with_paddle {
            collision_rect := rl.GetCollisionRec(paddle, ball)
            collision_rectangle_mid_x := collision_rect.x + collision_rect.width/2
            relative_intersect_x := paddle.x + (paddle.width/2) - collision_rectangle_mid_x
            normalized_intersect_x := relative_intersect_x / (paddle.width/2)
            bounce_angle := normalized_intersect_x * (5*3.14/12)
            ball_direction.x = -math.sin(bounce_angle)
            ball_direction.y = -math.cos(bounce_angle)
            ball.y = paddle.y - ball.height
        }
        """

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

        draw_rectangle_rec(p1_paddle, WHITE)
        draw_rectangle_rec(p2_paddle, WHITE)
        draw_rectangle_rec(ball, PINK)


        end_drawing()
        
        # Frame End

    close_window()

if __name__ == "__main__":
    main()
