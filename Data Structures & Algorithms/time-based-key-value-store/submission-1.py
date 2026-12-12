class TimeMap:

    def __init__(self):
        self.keyStore = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.keyStore:
            self.keyStore[key] = []
        
        self.keyStore[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        
        values = self.keyStore.get(key,[])

        l = 0
        r = len(values)

        while l < r:
            m = (l + r) // 2

            if values[m][1] > timestamp:
                r = m
            else:
                l = m + 1

        return "" if l == 0 else values[l - 1][0]

