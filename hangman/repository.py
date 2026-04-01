class SentenceRepository:
    def __init__(self, file_path):
        self.file_path = file_path
        self.sentences = self.load_sentences()

    def load_sentences(self):
        with open(self.file_path, 'r') as f:
            return [line.strip() for line in f if line.strip()]

    def save_sentences(self):
        with open(self.file_path, 'w') as f:
            for sentence in self.sentences:
                f.write(sentence + '\n')

    def add_sentence(self, sentence):
        if sentence not in self.sentences:
            self.sentences.append(sentence)
            self.save_sentences()
            return True
        return False

    def get_all_sentences(self):
        return self.sentences
