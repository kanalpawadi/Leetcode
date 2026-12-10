class Solution(object):
    def compress(self, chars):
        """
        :type chars: List[str]
        :rtype: int
        """
        if not chars:
         return ""

        result = []
        count = 1

        for i in range(1, len(chars)):
            if chars[i] == chars[i-1]:
                count += 1
            else:
                result.extend(chars[i-1])

                if count > 1:
                    result.extend(str(count))

                count = 1

        result.extend(chars[-1])

        if count > 1:
            result.extend(str(count))
        chars[:len(result)] = result
        return len(result)
