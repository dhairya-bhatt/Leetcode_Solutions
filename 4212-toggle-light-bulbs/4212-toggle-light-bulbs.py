from collections import Counter
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        counts = Counter(bulbs)
        return  sorted([bulb for bulb, count in counts.items() if count % 2 == 1])