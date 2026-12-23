"""Match complete paths using a trie of path segments."""


def split_path(path):
    return [part for part in path.split("/") if part]


class RouteTrieNode:
    def __init__(self):
        self.handler = None
        self.children = {}

    def insert(self, segment):
        if segment not in self.children:
            self.children[segment] = RouteTrieNode()
        return self.children[segment]


class RouteTrie:
    def __init__(self):
        self.root = RouteTrieNode()

    def insert(self, path, handler=None):
        node = self.root
        for segment in split_path(path):
            node = node.insert(segment)
        node.handler = handler

    def find(self, path):
        node = self.root
        for segment in split_path(path):
            node = node.children.get(segment)
            if node is None:
                return None
        return node.handler


class Router:
    split_path = staticmethod(split_path)

    def __init__(self, root_handler, invalid_handler):
        self.routes = RouteTrie()
        self.root = self.routes.root
        self.root_handler = root_handler
        self.invalid_handler = invalid_handler
        self.root.handler = root_handler

    def add_handler(self, path, data):
        self.routes.insert(path, data)

    def lookup(self, path):
        if not path:
            return self.invalid_handler
        handler = self.routes.find(path)
        return self.invalid_handler if handler is None else handler


if __name__ == "__main__":
    router = Router("index", "missing")
    router.add_handler("/home/about", "about")
    assert router.lookup("/") == "index"
    assert router.lookup("") == router.lookup("/home") == "missing"
    assert router.lookup("/home/about/") == "about"
    assert router.lookup("/home/about/me") == "missing"
    router.add_handler("/home", "home")
    router.add_handler("/home/about", 0)
    assert router.lookup("/home") == "home"
    assert router.lookup("/home/about") == 0
