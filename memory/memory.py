class Memory:
    def __init__(self):
        self.history = []

    def add(self, query, answer):
        self.history.append({"q": query, "a": answer})

    def get(self):
        return self.history[-3:]