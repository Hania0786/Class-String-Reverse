class Reverse:
    def __init__(self, s=""):
        self.s = s

    def reverse_words(self):
        words = self.s.split()
        return " ".join(word[::-1] for word in words)


text = input("Enter a string: ")
obj = Reverse(text)
print("Reversed string:", obj.reverse_words())