# File Handling & Error Handling Challenge
# ---------------------------------------
# Menu-driven program with two options:
# 1. File Read & Write Challenge
# 2. Error Handling Lab

def file_read_write():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, "r") as f:
            content = f.read()

        # Modify the content (convert to uppercase)
        modified_content = content.upper()

        with open("output.txt", "w") as f:
            f.write(modified_content)

        print("✅ Modified content saved to output.txt")

    except FileNotFoundError:
        print("❌ The file does not exist. Please check the filename.")
    except Exception as e:
        print("⚠️ An error occurred:", e)


def error_handling_lab():
    filename = input("Enter filename: ")

    try:
        with open(filename, "r") as f:
            print("📄 First 5 lines of the file:\n")
            for i in range(5):
                line = f.readline()
                if not line:
                    break
                print(line.strip())

    except FileNotFoundError:
        print("❌ File not found. Please try again.")
    except PermissionError:
        print("⚠️ You don’t have permission to read this file.")
    except Exception as e:
        print("⚠️ An unexpected error occurred:", e)


# Main Menu
while True:
    print("\n📂 File Handling Menu")
    print("1. File Read & Write Challenge")
    print("2. Error Handling Lab")
    print("3. Exit")

    choice = input("Choose an option (1-3): ")

    if choice == "1":
        file_read_write()
    elif choice == "2":
        error_handling_lab()
    elif choice == "3":
        print("👋 Exiting program. Goodbye!")
        break
    else:
        print("⚠️ Invalid choice. Please enter 1, 2, or 3.")
