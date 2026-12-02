import sys  # gives access to what the user typed in the terminal
from sklearn.feature_extraction.text import TfidfVectorizer  # tool that turns texts into TF-IDF numbers
from sklearn.metrics.pairwise import cosine_similarity  # tool that compares two lists of numbers
from load_corpus import documents, ds  # reuse the recipes loaded in load_corpus.py

# --- 1. Get the query from the terminal ---
if len(sys.argv) < 2:  # if the user typed no query
    print('Usage: python baseline_search.py "your query"')  # explain how to use the script
    sys.exit()  # stop the program
query = " ".join(sys.argv[1:])  # glue all the words after the script name into one query

# --- 2. Turn texts into TF-IDF vectors ---
vectorizer = TfidfVectorizer()  # create the TF-IDF tool
doc_vectors = vectorizer.fit_transform(documents)  # learn the vocabulary and score every recipe
query_vector = vectorizer.transform([query])  # score the query with the same rules

# --- 3. Compare the query with every recipe ---
scores = cosine_similarity(query_vector, doc_vectors)[0]  # one similarity score per recipe (0 = nothing in common, 1 = identical)

# --- 4. Show the 5 best recipes ---
top_indices = scores.argsort()[::-1][:5]  # sort from lowest to highest, reverse it, keep the first 5
print(f'Query: "{query}"')  # show the query
for rank, i in enumerate(top_indices, start=1):  # go through the 5 best results, numbered from 1
    i = int(i)  # make sure the index is a normal Python number
    title = ds[i]["Title"]  # get the recipe title from the original dataset
    preview = (ds[i]["Instructions"] or "")[:80]  # first 80 characters of the instructions
    print(f"{rank}. (score {scores[i]:.3f}) {title} - {preview}...")  # print rank, score, title and preview
