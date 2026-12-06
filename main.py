
def main():
    print("Program starting.")

    try:
        # Collect RGB values
        red_input = input("Insert red: ")
        red = int(red_input)

        if red < 0 or red > 255:
            print(f'Value "{red_input}" is out of the range 0-255.')
            raise ValueError

        green_input = input("Insert green: ")
        green = int(green_input)

        if green < 0 or green > 255:
            print(f'Value "{green_input}" is out of the range 0-255.')
            raise ValueError

        blue_input = input("Insert blue: ")
        blue = int(blue_input)

        if blue < 0 or blue > 255:
            print(f'Value "{blue_input}" is out of the range 0-255.')
            raise ValueError

        # Display RGB details
        print("RGB Details:")
        print(f"- Red {red}")
        print(f"- Green {green}")
        print(f"- Blue {blue}")
        print(f"- Hex #{red:02x}{green:02x}{blue:02x}")
        print(f"- R-byte(base-2): {red:08b}")
        print(f"- G-byte(base-2): {green:08b}")
        print(f"- B-byte(base-2): {blue:08b}")

    except ValueError:
        print("Couldn't perform the designed task due to the invalid input values.")

    print("Program ending.")


if __name__ == "__main__":
    main()
