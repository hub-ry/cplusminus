The time complexity is O(n).
If there is a duplicate, count both and remove(char), if there is one left, you can + 1. 

```
class Solution:
    def longestPalindrome(self, s: str) -> int:
        char_set = set()
        length = 0

        for char in s:
            if char in char_set:
                char_set.remove(char)
                length += 2
            else:
                char_set.add(char)
        

        if char_set:
            length += 1

        return length
```
