class Node:
    def __init__(self,  val: str = '',  left: "Node | None" = None,  right: "Node | None" = None):
        self.val = val
        self.children = dict()
        self.terminal = False

class Trie:
    def __init__(self):
        self.root: "Node | None" = Node()
        #self.size = 0

    def insert(self, word: str) -> None:
        root = self.root
        for ch in word:
            if ch not in root.children:
                root.children[ch] = Node(ch)
            root = root.children[ch]
        root.terminal = True
                

    def search(self, word: str) -> bool:
        root = self.root
        for ch in word:
            if ch not in root.children:
                return False
            root = root.children[ch]
        return  root.terminal


    def startsWith(self, prefix: str) -> bool:
            root = self.root
            for ch in prefix:
                if ch not in root.children:
                    return False
                root = root.children[ch]
            return True


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)
