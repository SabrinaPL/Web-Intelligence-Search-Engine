class Page:
    def __init__(self, url):
        self.url = url
        self.words = []
        self.word_positions = {}
        self.links = set()
        self.outgoing_links = set() # TODO: will be used later for inbound link calculation
        self.page_rank = 1.0 # TODO: page rank will be calculated later, so I set a default value for now