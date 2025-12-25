from search import search

def precision_at_k(relevant_docs, retrieved_docs, k):
    retrieved_k = retrieved_docs[:k]
    relevant_set = set(relevant_docs)
    hit = sum(1 for doc in retrieved_k if doc in relevant_set)
    return hit / k

def average_precision(relevant_docs, retrieved_docs):
    relevant_set = set(relevant_docs)
    score = 0.0
    hit = 0

    for i, doc in enumerate(retrieved_docs):
        if doc in relevant_set:
            hit += 1
            score += hit / (i + 1)

    if len(relevant_docs) == 0:
        return 0.0

    return score / len(relevant_docs)

def evaluate():
    ground_truth = {
        "kecerdasan buatan": ["doc7.txt", "doc35.txt", "doc1.txt"],
        "kesehatan": ["doc2.txt", "doc3.txt", "doc13.txt"],
        "olahraga": ["doc2.txt", "doc4.txt", "doc12.txt"]
    }

    ap_scores = []

    for query, relevant in ground_truth.items():
        results = search(query, top_k=10)
        retrieved = [doc for doc, score in results]

        p5 = precision_at_k(relevant, retrieved, 5)
        p10 = precision_at_k(relevant, retrieved, 10)
        ap = average_precision(relevant, retrieved)

        ap_scores.append(ap)

        print(f"\nQuery: {query}")
        print(f"Precision@5  = {p5:.2f}")
        print(f"Precision@10 = {p10:.2f}")
        print(f"AP           = {ap:.2f}")

    MAP = sum(ap_scores) / len(ap_scores)
    print("\n=== HASIL AKHIR ===")
    print(f"MAP = {MAP:.2f}")

if __name__ == "__main__":
    evaluate()
