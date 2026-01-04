class Page:
    def __init__(self, url):
        self.url = url
        self.words = []
        self.word_positions = {}
        self.links = set() # Set of URLs this page links to, used for PageRank calculation
        self.page_rank = 1.0 # Starting PageRank value