#THIS FILE IS AI GENERATED

import os
import re

def remove_specific_lines(input_filename, output_filename, phrase_to_remove):
    """
    Reads a file, removes lines containing a specific phrase OR lines matching 
    common page number/appendix patterns, and writes the result to a new file.

    Args:
        input_filename (str): The name of the original text file.
        output_filename (str): The name for the new file to save the result.
        phrase_to_remove (str): The exact phrase to search for and remove lines.
    """
    # Regex Pattern to identify unwanted lines:
    # 1. ^\d+$ : A line that contains ONLY digits (e.g., '1' or '2')
    # 2. ^p\.\s*\d+\.$ : 'p.' followed by optional spaces and digits, ending with a dot (e.g., 'p. 185.')
    # 3. ^APPENDIX\s*[A-Z]\s*\d+.* : 'APPENDIX' followed by a letter, digits, and any other characters (e.g., 'APPENDIX A 1041,', 'APPENDIX B 1097')
    # 4. ^\s*,\s*/*\s*\d+$ : Lines that are just commas, slashes, or digits (e.g., '/ 1')
    
    # Combined regex pattern:
    pattern = re.compile(r'^\s*(\d+|\s*p\.\s*\d+\.\s*|APPENDIX\s*[A-Z]\s*\d+.*|,\s*/\s*\d+)\s*$')

    try:
        # 1. Read the input file
        with open(input_filename, 'r', encoding='utf-8') as infile:
            lines = infile.readlines()

        # 2. Filter the lines
        filtered_lines = []
        for line in lines:
            # Check for the literal phrase match (original request)
            if phrase_to_remove in line:
                continue

            # Check for the pattern match (new request)
            if pattern.match(line.strip()):
                continue

            # If the line passed both checks, keep it
            filtered_lines.append(line)

        # 3. Write the filtered lines to the output file
        with open(output_filename, 'w', encoding='utf-8') as outfile:
            outfile.writelines(filtered_lines)

        print(f"✅ Processing complete.")
        print(f"Removed lines with the phrase or matching formatting patterns.")
        print(f"Output saved to: **{output_filename}**")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_filename}' was not found.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")


# --- Configuration ---
INPUT_FILE = "filtered_lotr.txt"
OUTPUT_FILE = "filtered_lotr2.txt"
PHRASE = "THE LORD OF THE RINGS"
# ---------------------

# --- Example of creating a dummy input file for testing (Optional) ---
if not os.path.exists(INPUT_FILE):
    dummy_content = (
        "This is a normal line of text.\n"
        "J.R.R. Tolkien wrote THE LORD OF THE RINGS.\n"
        "1\n"
        "p. 185.\n"
        "Another line here.\n"
        "2\n"
        "p. 201.\n"
        "APPENDIX A 1041,\n"
        "Some text / 1 that should stay.\n"
        "This is the end.\n"
        "APPENDIX B 1097\n"
        "p. 5.\n"
        "3\n"
        "  , / 1 \n"
        "THE LORD OF THE RINGS is good.\n"
    )
    with open(INPUT_FILE, 'w') as f:
        f.write(dummy_content)
    print(f"Created a dummy file: **{INPUT_FILE}** for testing.")
# --------------------------------------------------------------------

# Run the function
remove_specific_lines(INPUT_FILE, OUTPUT_FILE, PHRASE)