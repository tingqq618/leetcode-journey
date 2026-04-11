class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s: return ""
        
        start, end = 0, 0
        
        for i in range(len(s)):
            # 奇数长度回文，中心是 s[i]
            len1 = self.expandAroundCenter(s, i, i)
            # 偶数长度回文，中心是 s[i] 和 s[i+1]
            len2 = self.expandAroundCenter(s, i, i + 1)
            
            # 取两者中更长的回文长度
            curr_len = max(len1, len2)
            
            # 如果当前回文长度超过之前的记录，更新起始和结束位置
            if curr_len > end - start + 1:
                start = i - (curr_len - 1) // 2
                end = i + curr_len // 2
                
        return s[start:end+1]
        
    def expandAroundCenter(self, s: str, left: int, right: int) -> int:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        # 回文长度 = (right - 1) - (left + 1) + 1 = right - left - 1
        return right - left - 1
