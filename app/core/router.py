    class Router:

    def __init__(self):

        self.pages = {}

    def register(self, name, page):

        self.pages[name] = page

    def get(self, name):

        return self.pages.get(name)