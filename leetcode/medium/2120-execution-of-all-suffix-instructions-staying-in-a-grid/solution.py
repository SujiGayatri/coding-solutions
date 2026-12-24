class Solution:
    def executeInstructions(self, n: int, startPos: list[int], s: str) -> list[int]:
        ans = []

        for i in range(len(s)):
            row, col = startPos
            count = 0

            for j in range(i, len(s)):
                if s[j] == 'L':
                    col -= 1
                elif s[j] == 'R':
                    col += 1
                elif s[j] == 'U':
                    row -= 1
                elif s[j] == 'D':
                    row += 1

                if not (0 <= row < n and 0 <= col < n):
                    break

                count += 1

            ans.append(count)

        return ans