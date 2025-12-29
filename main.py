import unittest

class Stack:
    def __init__(self):
        self.list = []
        self.length = 0

    def push(self, element):
        self.list.append(element)
        self.length += 1

    def pop(self):
        if self.length == 0:
            return -1
        current_element = self.list[self.length-1]
        self.list.pop(self.length-1)
        self.length -= 1
        return current_element

    def peek(self):
        if self.length == 0:
            return -1
        return self.list[self.length-1]

    def is_empty(self):
        return True if len(self.list) else False

    def size(self):
        return self.length


def validity_of_parentheses(staples: str):
    stack = Stack()
    for staple in staples:
        if (staple == ")" and stack.peek() == "(") or\
            (staple == "}" and stack.peek() == "{") or \
            (staple == "]" and stack.peek() == "["):
            stack.pop()
        elif staple == "(" or staple == "{" or staple == "[":
            stack.push(staple)
    return True if not stack.size() else False

def most_popular_element(list_input: []):
    dict = {}
    for element in list_input:
        if element in dict.keys():
            dict[element] += 1
        else:
            dict[element] = 1

    max_count = 0
    result = 0
    for key, count in dict.items():
        if count > max_count:
            max_count = count
            result = key
    return result

def is_palindrome(str_input: str):
    for i in range(len(str_input)//2):
        if str_input[i] != str_input[len(str_input)-1-i]:
            return False
    return True

def two_sum(nums: list, target: int):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return None

def remove_duplicates(nums: []):
    result = []
    for i in range(len(nums)):
        if nums[i] not in result:
            result.append(nums[i])
    return result

print(validity_of_parentheses("({[][]})"))
print(most_popular_element([3,5,78,4,4,4,4,6,5,2,1,5]))
print(is_palindrome("казак"))
print(two_sum([2, 7, 11, 15],9))
print(remove_duplicates([1, 1, 2, 3, 3]))

class TestAlgorithms(unittest.TestCase):

    def test_valid_parentheses_simple(self):
        self.assertTrue(validity_of_parentheses("()"))

    def test_valid_parentheses_nested(self):
        print(validity_of_parentheses("({[][]})"))
        self.assertTrue(validity_of_parentheses("({[][]})"))

    def test_invalid_parentheses(self):
        self.assertFalse(validity_of_parentheses("("))
        self.assertFalse(validity_of_parentheses(")("))
        self.assertFalse(validity_of_parentheses("({[}])"))

    def test_empty_string(self):
        self.assertTrue(validity_of_parentheses(""))

    def test_most_popular_element_basic(self):
        self.assertEqual(most_popular_element([3, 5, 78, 4, 4, 4, 4, 6, 5, 2, 1, 5]), 4)
        self.assertEqual(most_popular_element([1, 2, 2, 3, 3, 3]), 3)

    def test_most_popular_element_single(self):
        self.assertEqual(most_popular_element([7]), 7)
        self.assertEqual(most_popular_element([1, 1]), 1)


    def test_palindrome_basic(self):
        self.assertTrue(is_palindrome("казак"))
        self.assertTrue(is_palindrome("racecar"))
        self.assertTrue(is_palindrome("a"))

    def test_palindrome_ignores_case_and_spaces(self):
        self.assertTrue(is_palindrome("А роза упала на лапу Азора".replace(" ", "").lower()))

    def test_not_palindrome(self):
        self.assertFalse(is_palindrome("hello"))
        self.assertFalse(is_palindrome("python"))

    def test_palindrome_empty(self):
        self.assertTrue(is_palindrome(""))

    def test_palindrome_with_numbers(self):
        self.assertTrue(is_palindrome("12321"))
        self.assertFalse(is_palindrome("12345"))

    def test_two_sum_basic(self):
        self.assertEqual(two_sum([2, 7, 11, 15], 9), [0, 1])
        self.assertEqual(two_sum([3, 2, 4], 6), [1, 2])

    def test_two_sum_duplicate_numbers(self):
        self.assertEqual(two_sum([3, 3], 6), [0, 1])

    def test_two_sum_no_solution(self):
        self.assertIsNone(two_sum([1, 2, 3], 7))

    def test_two_sum_single_element(self):
        self.assertIsNone(two_sum([5], 5))

