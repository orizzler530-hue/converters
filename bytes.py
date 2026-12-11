ask = input("Would you like to convert some bytes? (y/n):  ").strip().lower()
if ask == "n":
    y_count = 0
    sure = input("Are you sure? (y/n):  ").strip().lower()
    if sure == "y":
        y_count += 1
        sure_2 = input("Are you really sure? (y/n):  ").strip().lower()
        if sure_2 == "y":
            y_count += 1
            sure_3 = input("Are you really really sure? (y/n):  ").strip().lower()
            if sure_3 == "y":
                y_count += 1
                sure_4 = input("Are you really really really sure? (y/n):  ").strip().lower()
                if sure_4 == "y":
                    y_count += 1
                    sure_5 = input("Are you really really really really sure? (y/n):  ").strip().lower()
                    if sure_5 == "y":
                        y_count += 1
                        if y_count == 5:
                            print("You are very sure. Goodbye.")
    if sure == "y":
        def convert_bytes():
            while True:
                bytes_input = input("Enter the number of bytes to convert: ").strip()

                try:
                    bytes_value = int(bytes_input)
                    kilobytes = bytes_value / 1024
                    megabytes = kilobytes / 1024
                    gigabytes = megabytes / 1024

                    print(f"{bytes_value} bytes is equal to:")
                    print(f"{kilobytes:.2f} kilobytes")
                    print(f"{megabytes:.2f} megabytes")
                    print(f"{gigabytes:.2f} gigabytes")

                    try_again = input("Would you like to try again? (y/n):  ").strip().lower()
                    if try_again != "y":
                        print("bye boi")
                        break
                except ValueError:
                    print("Please enter a valid integer for bytes.")
                    try_again = input("Would you like to try again? (y/n):  ").strip().lower()
                    if try_again != "y":
                        print("bye boi")
                        break
                    elif try_again == "y":
                        continue

        convert_bytes()
