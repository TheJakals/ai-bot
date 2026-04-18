import unittest
from functions.write_file import write_file

class test_get_files_info(unittest.TestCase):
    def test_get_lorem(self):
        result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
        print(f'Result for current file:\n{result}')
    def test_get_main(self):
        result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
        print(f'Result for current file:\n{result}')
    def test_get_calculater(self):
        result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        print(f'Result for current file:\n{result}')
    
if __name__ == "__main__":
    unittest.main()
 
