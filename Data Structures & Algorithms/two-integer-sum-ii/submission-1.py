#Two Pointer solution
#if pointers greater than number, move right, if less, move left
#index + 1

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            Total = numbers[left] + numbers[right]
            if Total < target:
                left += 1
            elif Total > target:
                right -= 1
            else:
                return [left + 1, right + 1]

