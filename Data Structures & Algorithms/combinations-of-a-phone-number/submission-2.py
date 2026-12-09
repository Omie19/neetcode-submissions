class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []

        digitToChar = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        # 23
        def backtrack(i, curStr):
            # backtrack(1, "a")
            # len("a") == len("23") = false -> continue
            # len("ab") == len("23") = true -> append
            if len(curStr) == len(digits):
                res.append(curStr)
                return

            # c in digitsToChar[digits[0]] -> digitsToChar[2] -> "abc"
            for c in digitToChar[digits[i]]:
                # backtrack(1, "" + "a") -> backtrack(1, "a")
                # backtrack(1+1, "a" + "b") -> backtrack(2, "ab")
                backtrack(i+1, curStr + c)

        if digits:
            backtrack(0, "")

        return res
        