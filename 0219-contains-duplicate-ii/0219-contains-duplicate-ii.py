class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        freq={}
        for i in range(len(nums)):
            if nums[i] not in freq:
                freq[nums[i]]=i
            else:
                if i-freq[nums[i]]<=k:
                    return True
                else:
                    freq[nums[i]]=i

        return False
        