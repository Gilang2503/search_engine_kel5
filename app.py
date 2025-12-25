'''from search import search

while True:
    query = input("\nMasukkan query (exit untuk keluar): ")
    if query.lower() == "exit":
        break

    results = search(query)

    print("\nHasil pencarian:")
    for doc, score in results:
        print(f"{doc} -> {score:.4f}")'''


from flask import Flask, render_template, request
from search import search

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    query = ""

    if request.method == "POST":
        query = request.form["query"]
        results = search(query)

    return render_template("index.html", results=results, query=query)

if __name__ == "__main__":
    app.run(debug=True)
