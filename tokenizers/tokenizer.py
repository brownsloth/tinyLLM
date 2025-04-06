"""
First compression function in an NLP pipeline.
"""
class WordTokenizer:
	def __init__(self):
		self.vocab_stoi = {}
		self.inv_vocab_itos = {}
		#to avoid skipping over words not in vocab,we have a special token
		self.unknown_token = "[UNK]"

	def fit(self, text):
		#prepend so we dont run into difficulty if we have to increase vocab
		unique_words = [self.unknown_token]
		unique_words.extend(list(set(text.split())))
		self.vocab_stoi = {w:i for i,w in enumerate(unique_words)}
		self.inv_vocab_itos = {i:w for w,i in self.vocab_stoi.items()}

	def encode(self, text):
		#compress
		#Space as word boundary
		#Space is not in vocab
		return [self.vocab_stoi.get(w, self.vocab_stoi[self.unknown_token]) for w in text.split()]

	def decode(self, token_list):
		return " ".join([self.inv_vocab_itos[t] for t in token_list])