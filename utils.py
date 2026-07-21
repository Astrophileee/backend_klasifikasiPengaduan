import re
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory

# Inisialisasi hanya sekali saat modul diimport
stem_factory = StemmerFactory()
stemmer = stem_factory.create_stemmer()
stop_factory = StopWordRemoverFactory()
stopword = stop_factory.create_stop_word_remover()

def preprocess_text(text):
    if not isinstance(text, str):
        return ""
    # 1. Case Folding
    text = text.lower()
    # 2. Cleaning
    text = re.sub(r'[^a-z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    # 3. Stopword Removal
    text = stopword.remove(text)
    # 4. Stemming
    text = stemmer.stem(text)
    return text
