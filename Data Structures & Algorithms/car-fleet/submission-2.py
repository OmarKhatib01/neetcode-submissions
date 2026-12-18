class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = [[p, s] for p, s in zip(position, speed)]
        pairs.sort(reverse=True)
        fleets = []
        for p, s in pairs:
            fleets.append((target - p) / s)
            if len(fleets) >=2 and fleets[-1] <= fleets[-2]:
                fleets.pop()

        return len(fleets)
            