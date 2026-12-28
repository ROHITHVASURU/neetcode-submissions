class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        track = []
        fleet = 1

        for i in range(len(position)):
            car = (target - position[i], speed[i])
            track.append(car)
        track.sort()

        for i, (p, s) in enumerate(track):
            track[i] = p / s
        
        time = track[0]
        for t in track:
            if t > time:
                fleet += 1
                time = t
        return fleet