import os
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from preprocessing import preprocess

DOC_PATH = "data/documents"

def build_index():
    docs = []
    filenames = []

    for file in os.listdir(DOC_PATH):
        with open(os.path.join(DOC_PATH, file), encoding="utf-8") as f:
            docs.append(preprocess(f.read()))
            filenames.append(file)

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(docs)

    with open("index/tfidf.pkl", "wb") as f:
        pickle.dump((tfidf_matrix, vectorizer, filenames), f)

    print("Indexing selesai.")

if __name__ == "__main__":
    build_index()
