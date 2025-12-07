import turtle
import argparse


def koch_curve(t, length, level):

    if level == 0:
        t.forward(length)
    else:
        segment_length = length / 3
        
        koch_curve(t, segment_length, level - 1)
        
        t.left(60)
        
        koch_curve(t, segment_length, level - 1)
        
        t.right(120)
        
        koch_curve(t, segment_length, level - 1)
        
        t.left(60)
        
        koch_curve(t, segment_length, level - 1)


def koch_snowflake(t, length, level):

    for _ in range(3):
        koch_curve(t, length, level)
        t.right(120)


def setup_turtle(speed='fastest', width=2, color='blue'):

    screen = turtle.Screen()
    screen.setup(width=800, height=800)
    screen.bgcolor('white')
    screen.title('Koch Snowflake Fractal')
    
 
    t = turtle.Turtle()
    t.speed(speed)
    t.width(width)
    t.color(color)
    
    return t


def position_turtle(t, length):

    t.penup()
    t.goto(-length / 2, length / (2 * 1.732))
    t.setheading(0)
    t.pendown()


def get_user_input():

    parser = argparse.ArgumentParser(
        description='Generate Koch Snowflake fractal with specified recursion level'
    )
    parser.add_argument(
        '-l', '--level',
        type=int,
        help='Recursion level (0-7 recommended, default: 3)',
        default=None
    )
    parser.add_argument(
        '-s', '--size',
        type=int,
        help='Size of the snowflake (default: 300)',
        default=300
    )
    parser.add_argument(
        '--speed',
        type=str,
        choices=['fastest', 'fast', 'normal', 'slow', 'slowest'],
        help='Drawing speed (default: fastest)',
        default='fastest'
    )
    parser.add_argument(
        '--color',
        type=str,
        help='Line color (default: blue)',
        default='blue'
    )
    
    args = parser.parse_args()
    
    if args.level is None:
        while True:
            try:
                level = int(input("Enter recursion level (0-7 recommended): "))
                if level < 0:
                    print("Error: Recursion level must be non-negative")
                    continue
                if level > 7:
                    print("Warning: High recursion levels may take a long time to render")
                    confirm = input("Continue? (y/n): ")
                    if confirm.lower() != 'y':
                        continue
                break
            except ValueError:
                print("Error: Please enter a valid integer")
    else:
        level = args.level
    
    return level, args.size, args.speed, args.color


def calculate_complexity(level):

    return 3 * (4 ** level)


def main():

    print("=" * 60)
    print("KOCH SNOWFLAKE FRACTAL GENERATOR")
    print("=" * 60)
    print()
    
    try:
        level, size, speed, color = get_user_input()
        
        print(f"\nGenerating Koch Snowflake:")
        print(f"  - Recursion Level: {level}")
        print(f"  - Snowflake Size: {size}")
        print(f"  - Drawing Speed: {speed}")
        print(f"  - Color: {color}")
        print(f"  - Number of segments: {calculate_complexity(level)}")
        print(f"\nDrawing... Please wait.")
        print("(Close the window when you're done viewing the fractal)")
        print()
        
        t = setup_turtle(speed=speed, width=2, color=color)
        
        position_turtle(t, size)
        
        koch_snowflake(t, size, level)
        
        t.hideturtle()
        
        print("Drawing complete!")
        print("The fractal is now displayed in the graphics window.")
        
        turtle.done()
        
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user")
        turtle.bye()
    except Exception as e:
        print(f"\nError: {e}")
        turtle.bye()


if __name__ == "__main__":
    main()