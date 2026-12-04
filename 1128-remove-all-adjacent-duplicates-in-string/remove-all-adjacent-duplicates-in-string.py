class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[]
        for c in s:
            if len(stack)>0 and stack[-1]==c:
                stack.pop()
            else:
                stack.append(c)
        return "".join(stack)
        