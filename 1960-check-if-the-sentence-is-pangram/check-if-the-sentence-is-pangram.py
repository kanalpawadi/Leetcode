class Solution(object):
    def checkIfPangram(self, sentence):
        """
        :type sentence: str
        :rtype: bool
        """
        letters=set(sentence.lower())
        return all(ch in letters for ch in "qwertyuiopasdfghjklzxcvbnm")
        