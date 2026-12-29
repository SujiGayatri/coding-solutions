class Solution:
    def findingUsersActiveMinutes(self, logs: list[list[int]], k: int) -> list[int]:
        users = defaultdict(set)
        answer = [0] * k

        for user, time in logs:
            users[user].add(time)

        for minutes in users.values():
            answer[len(minutes) - 1] += 1

        return answer