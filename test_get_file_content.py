from functions.get_file_content import get_file_content, MAX_CHARS


def main():
    # 1) lorem truncation test
    lorem = get_file_content("calculator", "lorem.txt")
    print("Result for lorem.txt:")
    print("Length:", len(lorem))
    print("Ends with truncation message:", lorem.endswith(f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]'))
    print()

    # 2) print outputs for required cases
    print("Result for main.py:")
    print(get_file_content("calculator", "main.py"))
    print()

    print("Result for pkg/calculator.py:")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print()

    print("Result for /bin/cat:")
    print(get_file_content("calculator", "/bin/cat"))
    print()

    print("Result for pkg/does_not_exist.py:")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))


if __name__ == "__main__":
    main()
