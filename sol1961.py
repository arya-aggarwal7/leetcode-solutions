class Solution(object):
    def isPrefixString(self, s, words):

        combined_word = ""

        for word in words:

            combined_word += word

            if combined_word == s[:len(combined_word)]:
                if combined_word == s:
                    return True
            else:
                return False

        return False