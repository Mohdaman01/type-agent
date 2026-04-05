
from functions.get_file_content import get_file_content


def test_valid_directory():
    result = get_file_content(working_directory="calculator", file_path="main.py")
    print(result)    

    result = get_file_content(working_directory="calculator", file_path="pkg/calculator.py")
    print(result)

    result = get_file_content(working_directory="calculator", file_path="/bin/cat")
    print(result)

    result = get_file_content(working_directory="calculator", file_path="pkg/does_not_exist.py")
    print(result)

if __name__ == "__main__":
    test_valid_directory()