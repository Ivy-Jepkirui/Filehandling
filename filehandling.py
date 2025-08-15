def process_file(input_filename, output_filename):
    """Read from input file and write a modified version to output file."""
    try:
        with open(input_filename, 'r') as infile:
            content = infile.read()
    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' was not found.")
        return
    except PermissionError:
        print(f"Error: Permission denied when trying to read '{input_filename}'.")
        return

    # Modify content (example: convert to uppercase)
    modified = content.upper()

    try:
        with open(output_filename, 'w') as outfile:
            outfile.write(modified)
        print(f"Successfully wrote modified content to '{output_filename}'.")
    except Exception as e:
        print(f"Error writing to '{output_filename}': {e}")

def main():
    input_filename = input("Enter the name of the file to read: ")
    output_filename = input("Enter the name of the output file: ")
    process_file(input_filename, output_filename)

if __name__ == "__main__":
    main()
