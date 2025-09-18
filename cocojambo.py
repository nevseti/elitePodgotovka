from collections import deque


def t1(s: str) -> bool:
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    for char in s:
        if char in mapping:
            top_element = stack.pop() if stack else '#'
            if mapping[char] != top_element:
                return False
        else:
            stack.append(char)

    return not stack


def t2(nums1, m, nums2, n):
    i = m - 1
    j = n - 1
    k = m + n - 1

    while i >= 0 and j >= 0:
        if nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1

    while j >= 0:
        nums1[k] = nums2[j]
        j -= 1
        k -= 1

def t3(prices: list[int]) -> int:
    max_price = max_diff = 0
    for price in reversed(prices):
        max_diff = max(max_diff, max_price - price)
        max_price = max(max_price, price)
    return max_diff

def t4(s: str, t: str) -> bool:
    return sorted(s) == sorted(t)

class RecentCounter:
    def __init__(self):
        self.q = deque()

    def ping(self, t: int) -> int:
        self.q.append(t)
        while self.q[0] < t - 3000:
            self.q.popleft()
        return len(self.q)





# print(isValid("(){}[]{{}}"))
#
# arr1=[1,2,3,4,5,6,0,0,0,0]
# arr2=[1,2,2,3,4,5,6,7,8,9,9,9]
# merge(arr1,6,arr2,4)
# print(arr1)

# print(maxProfit([7,6,4,3,1]))

# print(t4('абвгд','дгбва'))

# recentCounter = RecentCounter()
# print(recentCounter.ping(1))
# print(recentCounter.ping(100))
# print(recentCounter.ping(3001))
# print(recentCounter.ping(3002))


