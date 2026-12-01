import unittest

from my_sum import sum


class TestSum(unittest.TestCase):
    def test_list_int(self):
        """
        Test that it can sum a list of integers
        """
        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 6)

if __name__ == "__main__":
    unittest.main()

#Test Results
#.
#-----------
#Ran 1 test in 0.000s
#
#OK

#This result means that the test passed successfully. The function `sum` 
# correctly summed the list of integers `[1, 2, 3]` 
# to produce the expected result of `6`.