class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # 哈希表记录字符及其最后一次出现的索引
        char_map = {}
        left = 0
        max_length = 0
        
        for right, char in enumerate(s):
            # 如果字符已经在哈希表中，且其位置在 left 右侧
            if char in char_map and char_map[char] >= left:
                # 窗口左侧收缩到该重复字符的下一位置
                left = char_map[char] + 1
            
            # 更新当前字符的最新索引
            char_map[char] = right
            
            # 计算当前窗口大小并更新最大长度
            max_length = max(max_length, right - left + 1)
            
        return max_length
