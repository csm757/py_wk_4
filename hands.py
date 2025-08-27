def modify_content(text):
    """
    Example modification function:
    Convert text to uppercase and add line numbers.
    """
    lines = text.splitlines()
    modified_lines = [f"{i+1}: {line.upper()}" for i, line in enumerate(lines)]
    return "\n".join(modified_lines)


def main():
    # Ask user for filename
    input_file = input("Enter the filename to read: ")

    try:
        # Try to open the file
        with open(input_file, "r") as f:
            content = f.read()

        # Modify the content
        modified_content = modify_content(content)

        # Create new filename
        output_file = f"modified_{input_file}"

        # Write modified content
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"Modified content has been written to '{output_file}'")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
    except PermissionError:
        print(f"Error: Permission denied when trying to read '{input_file}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
