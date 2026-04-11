class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        # 确保 nums1 是较短的数组，以优化二分查找效率
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
            
        m, n = len(nums1), len(nums2)
        left, right = 0, m
        half_len = (m + n + 1) // 2
        
        while left <= right:
            i = (left + right) // 2
            j = half_len - i
            
            # i 太小，需要右移
            if i < m and nums2[j-1] > nums1[i]:
                left = i + 1
            # i 太大，需要左移
            elif i > 0 and nums1[i-1] > nums2[j]:
                right = i - 1
            # i 刚好合适
            else:
                max_of_left = 0
                if i == 0: max_of_left = nums2[j-1]
                elif j == 0: max_of_left = nums1[i-1]
                else: max_of_left = max(nums1[i-1], nums2[j-1])
                
                # 如果总数是奇数，直接返回左半部分最大值
                if (m + n) % 2 == 1:
                    return float(max_of_left)
                
                # 如果总数是偶数，还需要找到右半部分最小值
                min_of_right = 0
                if i == m: min_of_right = nums2[j]
                elif j == n: min_of_right = nums1[i]
                else: min_of_right = min(nums1[i], nums2[j])
                
                return (max_of_left + min_of_right) / 2.0
        
        return 0.0
