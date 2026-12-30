class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # traverse in reverse
        max_element = -1
        for i in range(len(arr) - 1, -1, -1):
            tmp = max(max_element, arr[i])
            arr[i] = max_element
            max_element = tmp

        return arr