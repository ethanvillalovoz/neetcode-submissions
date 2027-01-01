class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        
        right = -1

        for i in range(len(arr) - 1, -1, -1):
            if arr[i] > right:
                arr[i], right = right, arr[i]
            else:
                arr[i] = right

        return arr
