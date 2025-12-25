import pickle
from sklearn.metrics.pairwise import cosine_similarity
from preprocessing import preprocess

def search(query, top_k=10):
    with open("index/tfidf.pkl", "rb") as f:
        tfidf_matrix, vectorizer, filenames = pickle.load(f)

    query = preprocess(query)
    query_vec = vectorizer.transform([query])

    similarities = cosine_similarity(query_vec, tfidf_matrix)[0]
    ranked = sorted(zip(filenames, similarities), key=lambda x: x[1], reverse=True)

    return ranked[:top_k]
