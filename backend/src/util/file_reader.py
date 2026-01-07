from pathlib import Path
from src.util.page import Page

# Convert words to ID (hash map)
class FileReader:
    def __init__(self):
        self.pages = []
        self.word_to_id = {}

    def read_files(self, games_links, programming_links, games_words, programming_words):

        # Logic to use size of hash map as counter (based on the lecture material)
        def get_id_for_word(word):
            if word in self.word_to_id:
                return self.word_to_id[word]
            word_id = len(self.word_to_id)
            self.word_to_id[word] = word_id
            return word_id

        for links_dir, words_dir in (
            (games_links, games_words),
            (programming_links, programming_words),
        ):
            links_dir = Path(links_dir)
            words_dir = Path(words_dir)

            if not links_dir.is_dir() or not words_dir.is_dir():
                raise ValueError("Links and Words paths must be directories")

            for word_file in words_dir.iterdir():
                if not word_file.is_file():
                    continue
                
                link_file = links_dir / word_file.name

                # Create new page object
                page = Page(url=f'https://en.wikipedia.org/wiki/{word_file.name}')

                # Read words
                with open(word_file, encoding="utf-8") as wf:
                    for position, word in enumerate(wf.read().split()):
                        word_id = get_id_for_word(word.lower())  # Convert to lowercase for case-insensitive matching
                        page.words.append(word_id)
                        
                        # Track word positions for document_location metric
                        if word_id not in page.word_positions:
                            page.word_positions[word_id] = []
                        page.word_positions[word_id].append(position)

                # Read links (if link file exists)
                if link_file.exists():
                    with open(link_file, encoding="utf-8") as lf:
                        page.links = {
                            f'https://en.wikipedia.org{line.strip()}'
                            for line in lf
                            if line.strip()
                        }

                self.pages.append(page)
