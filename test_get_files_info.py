import unittest
from functions.get_file_info import get_files_info

class test_get_files_info(unittest.TestCase):
    def test_current_directory(self):
        result = get_files_info("calculator", ".")
        print(f'Result for current directory:\n{result}')
    def test_pkg_directory(self):
        result = get_files_info("calculator", "pkg")
        print(f'Result for \'pkg\' directory:\n{result}')
    def test_bin_directory(self):
        result = get_files_info("calculator", "/bin")
        print(f'Results for \'/bin\' directory:\n{result}')
    def test_files_directory(self):
        result = get_files_info("calculator", "../")
        print(f'Result for \'../\' directory:\n{result}')

if __name__ == "__main__":
    unittest.main()
        
