# Week 4 Assignment - File Handling & Exception Handling
# Student: Alembesh Getaneh
# Department: Computer Science
# Program: PLP, July 2025 Cohort
# Description:
#   This program reads content from a file, modifies it,
#   and writes the modified content to a new file.
#   It also handles errors gracefully if the file does not exist.

def read_and_modify_file(input_filename, output_filename):
    """Reads a file, modifies its content, and writes to a new file."""
    try:
        # Open and read the original file
        with open(input_filename, "r") as file:
            content = file.read()

        # Modify the content (personalized: convert text to uppercase)
        modified_content = content.upper()

        # Write modified content into a new file
        with open(output_filename, "w") as file:
            file.write(modified_content)

        print(f"✅ File processed successfully! Modified version saved as '{output_filename}'.")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_filename}' was not found. Please check the filename and try again.")
    except PermissionError:
        print(f"❌ Error: Permission denied when trying to read '{input_filename}'.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Main program
if __name__ == "__main__":
    print("📂 Welcome to the File Read & Write Challenge!")
    filename = input("Enter the name of the file you want to read: ").strip()
    output_file = "modified_" + filename  # personalized output name

    read_and_modify_file(filename, output_file)
