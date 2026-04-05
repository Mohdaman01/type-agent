
from functions.get_files_info import get_files_info


def test_valid_directory():
    result = get_files_info(working_directory="calculator", directory=".")
    print("Result for current directory:")
    print(result)    

    result = get_files_info(working_directory="calculator", directory="pkg")
    print("Result for 'pkg' directory:")
    print(result)

    result = get_files_info(working_directory="calculator", directory="/bin")
    print("Result for '/bin' directory:")
    print(result)

    result = get_files_info(working_directory="calculator", directory="../")
    print("Result for '../' directory:")
    print(result)

if __name__ == "__main__":
    test_valid_directory()

