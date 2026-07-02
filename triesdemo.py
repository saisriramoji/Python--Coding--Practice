class TrieNode:
    def __init__(self):
        self.child={}
        self.end=False

class Trie:
    def __init__(self):
        self.root=TrieNode()

    def insert(self, word):
        node=self.root
        for ch in word:
            if ch not in node.child:
                node.child[ch]=TrieNode()
            node=node.child[ch]
        node.end=True

    def search(self, word):
        node=self._search_prefix(word)
        return node is not None and node.end
    
    def _search_prefix(self, word):
        node=self.root
        for ch in word:
            if ch not in node.child:
                return None
            node=node.child[ch]

        return node
    
    def startwith(self, prefix):
        return self._search_prefix(prefix) is not None

    

trie=Trie()
trie.insert('apple')
trie.insert('mango')
trie.insert('orange')
print('insertion is completed')
print(trie.search('apple'))
print(trie.search('app'))
print(trie.startwith('oran'))
