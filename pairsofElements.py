
class pairs_elements:

    def twoSum(self, nums, targets):
        lookup = {}
        for i, num in enumerate(nums):
            if targets - num in lookup:
                return (lookup[targets - num], i)
            lookup[num]=i
value = int(input("Enter sum for which you want to make this search : "))

print(f"index1={pairs_elements().twoSum((10, 20, 30, 40, 50, 60, 70),value)}")