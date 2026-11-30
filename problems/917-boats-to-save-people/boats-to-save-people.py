class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people = sorted(people)
        l = 0
        r = len(people) - 1

        boats = 0
        while (l <= r):
            if (people[r] + people[l] > limit):
                boats += 1
                r -= 1
            else:
                boats += 1
                r -= 1
                l += 1
        return boats 