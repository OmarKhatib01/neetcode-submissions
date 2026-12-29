class TimeMap:

    def __init__(self):
        self.timemap=collections.defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timemap[key].append([timestamp,value])

    def get(self, key: str, timestamp: int) -> str:
        values=self.timemap[key]
    
        res = ""
        l, r = 0, len(values)-1
        while l<=r:
            m = (l+r) // 2
            cur_time, cur_val = values[m]
            if cur_time > timestamp:
                r = m - 1
            elif cur_time < timestamp:
                res = cur_val
                l = m + 1
            else:
                return cur_val
        return res
            


        
