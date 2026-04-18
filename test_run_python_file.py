import unittest
from functions.run_python_file import run_python_file

class test_get_files_info(unittest.TestCase):
    def test_run_python_file(self):
        result = run_python_file("calculator", "main.py")
        print(f'Result for current file:\n{result}')
    def test_run_python_file_calc(self):
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        print(f'Result for current file:\n{result}')
    def test_run_python_file_calc_no_args(self):
        result = run_python_file("calculator", "tests.py")
        print(f'Result for current file:\n{result}')
    def test_run_python_file_other_calc(self):
        result = run_python_file("calculator", "../main.py")
        print(f'Result for current file:\n{result}')
    def test_run_no_python_file(self):
        result = run_python_file("calculator", "nonexistent.py")
        print(f'Result for current file:\n{result}')
    def test_run_non_python_file(self):
        result = run_python_file("calculator", "lorem.txt")
        print(f'Result for current file:\n{result}')



if __name__ == "__main__":
    unittest.main()
 
