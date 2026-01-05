from pyray import *

#
# First thing's first. Let's get a window displayed.
# In this one, I've set up the initial game loop with some annotations in the comments
#
# Change the color of the clear_background call 

screen_size = 720

def main():
    # Initialize a Window, ready to be used
    init_window(screen_size, screen_size, "Pong")

    # Set the frame rate for the below loop to run at
    # Each iteration in the loop will be a constant ~16ms unless there is some issue
    # This is to ensure stable timing and frame rate
    set_target_fps(60)

    while not window_should_close(): # while the user doesn't exit the application keep iterating over the following code
        # Start of Frame
        begin_drawing() # <- Allow draw calls to start for this frame here
        clear_background(WHITE) # <- Clear the entire window to this color. If there was anything drawn on this window, they will be "erased". This is typically called before any other drawing functions
        end_drawing() # <- Display anything called after begin_drawing
        # End of Frame

    close_window()

if __name__ == "__main__":
    main()
