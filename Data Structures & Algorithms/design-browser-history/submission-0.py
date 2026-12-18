class BrowserHistory:

    def __init__(self, homepage: str):
        self.homepage = homepage
        self.browser_history = []
        self.browser_history.append(homepage)
        self.current_page_position = 0

    def visit(self, url: str) -> None:
        while len(self.browser_history) != self.current_page_position + 1 :
            self.browser_history.pop()
        self.browser_history.append(url)
        self.current_page_position += 1    

    def back(self, steps: int) -> str:
        if self.current_page_position - steps < 0:
            self.current_page_position = 0
            return self.browser_history[self.current_page_position]
        self.current_page_position -= steps
        return self.browser_history[self.current_page_position]      

    def forward(self, steps: int) -> str:
        if self.current_page_position + steps > len(self.browser_history) - 1:
            self.current_page_position = len(self.browser_history) - 1
            return self.browser_history[self.current_page_position]
        self.current_page_position += steps
        return self.browser_history[self.current_page_position] 
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)