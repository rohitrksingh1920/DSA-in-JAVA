class Solution:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        return max(enumerate(mat), key=lambda x: (sum(x[1]), -x[0]))[0], max(map(sum, mat))