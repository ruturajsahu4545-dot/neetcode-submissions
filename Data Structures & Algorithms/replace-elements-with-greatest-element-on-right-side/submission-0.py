class Solution:
    def replaceElements(self, arr):
        largest = -1

        for i in range(len(arr)-1, -1, -1):
            current = arr[i]
            arr[i] = largest
            largest = max(largest, current)

        return arr