class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people = sorted(people)
        l = 0
        r = len(people) - 1

        boats = 0
        while (l <= r):
            if l == r:
                boats += 1
                return boats
            if (people[r] + people[l] <= limit):
                l+= 1
            r -= 1
            boats += 1

        return boats 