"""Run a few solutions on LeetCode's example inputs: python demo.py"""
import glob
import importlib.util


def load(problem_number):
    path = glob.glob(f"{problem_number}-*/*.py")[0]
    spec = importlib.util.spec_from_file_location(f"p{problem_number}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution(), path.split("/")[0]


EXAMPLES = [
    (1, "twoSum", ([2, 7, 11, 15], 9), [0, 1]),
    (3, "lengthOfLongestSubstring", ("abcabcbb",), 3),
    (5, "longestPalindrome", ("cbbd",), "bb"),
    (11, "maxArea", ([1, 8, 6, 2, 5, 4, 8, 3, 7],), 49),
    (12, "intToRoman", (1994,), "MCMXCIV"),
    (13, "romanToInt", ("MCMXCIV",), 1994),
    (20, "isValid", ("()[]{}",), True),
    (22, "generateParenthesis", (3,), ["((()))", "(()())", "(())()", "()(())", "()()()"]),
]

if __name__ == "__main__":
    passed = 0
    for number, method, args, expected in EXAMPLES:
        solution, name = load(number)
        result = getattr(solution, method)(*args)
        ok = sorted(result) == sorted(expected) if isinstance(expected, list) and method == "generateParenthesis" else result == expected
        passed += ok
        call = f"{method}({', '.join(map(repr, args))})"
        print(f"{'✔' if ok else '✘'} #{number:<3} {call:<40} -> {result!r}")
    print(f"\n{passed}/{len(EXAMPLES)} examples passed")
