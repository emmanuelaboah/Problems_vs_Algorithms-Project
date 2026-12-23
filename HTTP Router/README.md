# Routing with a trie

The [router](HTTPRouter.py) stores a handler at the end of a path. Registering `/home/about` creates a node for `home`, but a lookup for `/home` returns the fallback until that path has its own handler. Leading, trailing and repeated slashes are ignored. An empty string returns the fallback.

Run `python HTTPRouter.py` here to check exact matches, missing routes and handler replacement.
