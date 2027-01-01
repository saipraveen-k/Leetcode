"""Runs every solution against known answers: python -m pytest"""
import collections
import typing
from pathlib import Path

import pytest


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def load(number):
    """The Solution class of a problem, with the names LeetCode provides."""
    path = next(next(Path(__file__).parent.glob(f'{number}-*')).glob('*.py'))
    names = {**vars(typing), **vars(collections), 'ListNode': ListNode}
    exec(compile(path.read_text(encoding='utf-8'), str(path), 'exec'), names)
    return names['Solution']()


def linked(values):
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def values(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


def groups(found):
    return sorted(sorted(group) for group in found)


CASES = [
    (1, 'twoSum', ([2, 7, 11, 15], 9), [0, 1]),
    (1, 'twoSum', ([3, 3], 6), [0, 1]),
    (3, 'lengthOfLongestSubstring', ('abcabcbb',), 3),
    (3, 'lengthOfLongestSubstring', ('',), 0),
    (3, 'lengthOfLongestSubstring', ('abba',), 2),
    (5, 'longestPalindrome', ('cbbd',), 'bb'),
    (5, 'longestPalindrome', ('a',), 'a'),
    (6, 'convert', ('PAYPALISHIRING', 3), 'PAHNAPLSIIGYIR'),
    (6, 'convert', ('AB', 1), 'AB'),
    (7, 'reverse', (-120,), -21),
    (7, 'reverse', (1534236469,), 0),
    (8, 'myAtoi', ('   -042',), -42),
    (8, 'myAtoi', ('words and 987',), 0),
    (8, 'myAtoi', ('-91283472332',), -2147483648),
    (8, 'myAtoi', ('+-12',), 0),
    (8, 'myAtoi', ('',), 0),
    (9, 'isPalindrome', (121,), True),
    (9, 'isPalindrome', (-121,), False),
    (9, 'isPalindrome', (10,), False),
    (10, 'isMatch', ('aa', 'a'), False),
    (10, 'isMatch', ('aab', 'c*a*b'), True),
    (10, 'isMatch', ('ab', '.*'), True),
    (11, 'maxArea', ([1, 8, 6, 2, 5, 4, 8, 3, 7],), 49),
    (12, 'intToRoman', (1994,), 'MCMXCIV'),
    (12, 'intToRoman', (3749,), 'MMMDCCXLIX'),
    (13, 'romanToInt', ('MCMXCIV',), 1994),
    (14, 'longestCommonPrefix', (['flower', 'flow', 'flight'],), 'fl'),
    (14, 'longestCommonPrefix', (['dog', 'racecar'],), ''),
    (20, 'isValid', ('([]){}',), True),
    (20, 'isValid', ('([)]',), False),
    (20, 'isValid', (']',), False),
    (28, 'strStr', ('sadbutsad', 'sad'), 0),
    (28, 'strStr', ('leetcode', 'leeto'), -1),
    (29, 'divide', (7, -3), -2),
    (29, 'divide', (-2147483648, -1), 2147483647),
    (29, 'divide', (-2147483648, 1), -2147483648),
    (32, 'longestValidParentheses', (')()())',), 4),
    (32, 'longestValidParentheses', ('()(()',), 2),
    (33, 'search', ([4, 5, 6, 7, 0, 1, 2], 0), 4),
    (33, 'search', ([4, 5, 6, 7, 0, 1, 2], 3), -1),
    (33, 'search', ([3, 1], 1), 1),
    (34, 'searchRange', ([5, 7, 7, 8, 8, 10], 8), [3, 4]),
    (34, 'searchRange', ([], 0), [-1, -1]),
    (35, 'searchInsert', ([1, 3, 5, 6], 2), 1),
    (35, 'searchInsert', ([1, 3, 5, 6], 7), 4),
    (38, 'countAndSay', (1,), '1'),
    (38, 'countAndSay', (6,), '312211'),
]


@pytest.mark.parametrize('number, method, args, expected', CASES)
def test_returns(number, method, args, expected):
    result = getattr(load(number), method)(*args)
    assert (list(result) if isinstance(expected, list) else result) == expected


@pytest.mark.parametrize('number, method, args, expected', [
    (15, 'threeSum', ([-1, 0, 1, 2, -1, -4],), [[-1, -1, 2], [-1, 0, 1]]),
    (15, 'threeSum', ([0, 0, 0, 0],), [[0, 0, 0]]),
    (18, 'fourSum', ([1, 0, -1, 0, -2, 2], 0), [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]),
    (18, 'fourSum', ([2, 2, 2, 2, 2], 8), [[2, 2, 2, 2]]),
    (39, 'combinationSum', ([2, 3, 6, 7], 7), [[2, 2, 3], [7]]),
    (39, 'combinationSum', ([2], 1), []),
])
def test_finds_groups_in_any_order(number, method, args, expected):
    assert groups(getattr(load(number), method)(*args)) == expected


@pytest.mark.parametrize('number, method, lists, extra, expected', [
    (2, 'addTwoNumbers', ([2, 4, 3], [5, 6, 4]), (), [7, 0, 8]),
    (2, 'addTwoNumbers', ([9, 9, 9], [1]), (), [0, 0, 0, 1]),
    (19, 'removeNthFromEnd', ([1, 2, 3, 4, 5],), (2,), [1, 2, 3, 5]),
    (19, 'removeNthFromEnd', ([1],), (1,), []),
    (21, 'mergeTwoLists', ([1, 2, 4], [1, 3, 4]), (), [1, 1, 2, 3, 4, 4]),
    (21, 'mergeTwoLists', ([], [0]), (), [0]),
    (24, 'swapPairs', ([1, 2, 3],), (), [2, 1, 3]),
    (25, 'reverseKGroup', ([1, 2, 3, 4, 5],), (3,), [3, 2, 1, 4, 5]),
    (25, 'reverseKGroup', ([1, 2, 3, 4],), (2,), [2, 1, 4, 3]),
])
def test_linked_lists(number, method, lists, extra, expected):
    assert values(getattr(load(number), method)(*map(linked, lists), *extra)) == expected


def test_merge_k_lists():
    solution = load(23)
    assert values(solution.mergeKLists([linked([1, 4, 5]), linked([1, 3, 4]), linked([2, 6])])) == [1, 1, 2, 3, 4, 4, 5, 6]
    assert values(solution.mergeKLists([])) == []


def test_generate_parentheses():
    assert sorted(load(22).generateParenthesis(3)) == ['((()))', '(()())', '(())()', '()(())', '()()()']


@pytest.mark.parametrize('number, method, nums, extra, kept', [
    (26, 'removeDuplicates', [0, 0, 1, 1, 2], (), [0, 1, 2]),
    (27, 'removeElement', [3, 2, 2, 3], (3,), [2, 2]),
])
def test_removes_in_place(number, method, nums, extra, kept):
    length = getattr(load(number), method)(nums, *extra)
    assert length == len(kept) and sorted(nums[:length]) == kept


@pytest.mark.parametrize('nums, expected', [
    ([1, 2, 3], [1, 3, 2]), ([3, 2, 1], [1, 2, 3]), ([1, 1, 5], [1, 5, 1]), ([2, 3, 1], [3, 1, 2]),
])
def test_next_permutation(nums, expected):
    load(31).nextPermutation(nums)
    assert nums == expected


PUZZLE = ['53..7....', '6..195...', '.98....6.', '8...6...3', '4..8.3..1', '7...2...6', '.6....28.', '...419..5', '....8..79']
SOLVED = ['534678912', '672195348', '198342567', '859761423', '426853791', '713924856', '961537284', '287419635', '345286179']


def test_sudoku():
    board = [list(row) for row in PUZZLE]
    assert load(36).isValidSudoku(board) is True
    load(37).solveSudoku(board)
    assert [''.join(row) for row in board] == SOLVED

    board = [list(row) for row in PUZZLE]
    board[0][0] = '8'
    assert load(36).isValidSudoku(board) is False
