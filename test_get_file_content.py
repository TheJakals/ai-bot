import unittest
from functions.get_file_content import get_file_content

class test_get_files_info(unittest.TestCase):
    def test_get_lorem(self):
        result = get_file_content("calculator", "lorem.txt")
        print(f'Result for current file:\n{result}')
    def test_get_main(self):
        result = get_file_content("calculator", "main.py")
        print(f'Result for current file:\n{result}')
    def test_get_calculater(self):
        result = get_file_content("calculator", "pkg/calculator.py")
        print(f'Result for current file:\n{result}')
    def test_get_cat(self):
        result = get_file_content("calculator", "/bin/cat")
        print(f'Result for current file:\n{result}')
    def test_get_calculater2(self):
        result = get_file_content("calculator", "pkg/does_not_exist.py")
        print(f'Result for current file:\n{result}')


if __name__ == "__main__":
    unittest.main()
 
