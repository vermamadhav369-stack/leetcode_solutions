class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()

        if len(pattern) != len(words):
            return False

        letter = {}
        word_dict = {}

        for alphabet,word in zip(pattern,words):

            if alphabet in letter:
                if letter[alphabet] != word:
                    return False
            letter[alphabet] = word

            if word in word_dict:
                if word_dict[word] != alphabet:
                    return False
            word_dict[word] = alphabet

        return True