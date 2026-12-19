class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        # s_length = len(s)

        # prefix_string_length = 0

        # prefix_string = ""

        # for word in words:
        #     if prefix_string_length >= s_length:
        #         break

        #     prefix_string_length += len(word)
        #     prefix_string += word

        # return prefix_string == s

        j = 0
        n = len(s)

        for word in words:
            word_length = len(word)

            if n >= word_length and s[j:j+word_length] == word:
                n = n - word_length
                j = j + word_length

            else:
                return False

            if n == 0:
                return True


        return n==0