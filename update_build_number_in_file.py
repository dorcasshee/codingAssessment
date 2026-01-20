# Assignment 2: Refactor script to update version number

import os
import re
import sys

def update_build_number_in_file(source_path, filename, prefix, build_num):
    """Update the build number in the specified file"""
    
    pattern = rf"{prefix}\s*\d+"
    replacement = f"{prefix}{build_num}"

    file_path = os.path.join(source_path, "develop", "global", "src", filename)
    
    try:
        os.chmod(file_path, 0o755)
        
        with open(file_path, 'r') as input_file, open(file_path + "1", 'w') as output_file:
            for line in input_file.readlines():
                line = re.sub(pattern, replacement, line)
                output_file.write(line)
                
        # Remove original file and rename new file to original file name
        os.replace(file_path + "1", file_path)
                
    except FileNotFoundError:
        sys.exit(f"Error: {file_path} The file does not exist.")


def main():
    source_path = os.environ.get("SourcePath") or sys.exit("Error: SourcePath environment variable is not set or incorrect. Please verify.")
    build_num = os.environ.get("BuildNum") or sys.exit("Error: BuildNum environment variable is not set or incorrect. Please verify.")

    update_build_number_in_file(source_path, "SConstruct", "point=", build_num)
    update_build_number_in_file(source_path, "VERSION", "ADLMSDK_VERSION_POINT=", build_num)


if __name__ == "__main__":
    main()
