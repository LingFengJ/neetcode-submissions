class PrefixTree:

    def __init__(self):
        self.letter = ""
        self.child = dict()
        self.depth = 0
        self.ending = False

    def insert(self, word: str) -> None:
        tree = self
        for i in range(len(word)):
            if word[i] in tree.child:
                tree = tree.child[word[i]]
                continue
            else:
                tree.child[word[i]] = PrefixTree()
                tree.child[word[i]].letter = word[i]
                tree.child[word[i]].depth = tree.depth + 1
                tree = tree.child[word[i]]
        tree.ending = True

    def search(self, word: str) -> bool:
        tree = self
        for i in range(len(word)):
            if word[i] in tree.child:
                tree = tree.child[word[i]]
            else:
                return False
        return tree.ending

    def startsWith(self, prefix: str) -> bool:
        tree = self
        word = prefix
        for i in range(len(word)):
            if word[i] in tree.child:
                tree = tree.child[word[i]]
            else:
                return False
        return True
        