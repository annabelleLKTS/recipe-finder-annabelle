from datasets import load_dataset  # import the Hugging Face function that downloads datasets

# --- 1. Download the recipes ---
ds = load_dataset("Hieu-Pham/kaggle_food_recipes", split="train")  # download the corpus; ds keeps all the original columns

# --- 2. Build the list of documents ---
documents = []  # empty list: it will contain one text per recipe
for recipe in ds:  # go through the recipes one by one
    title = recipe["Title"] or ""  # the recipe title (empty text if missing)
    ingredients = recipe["Cleaned_Ingredients"] or ""  # the list of ingredients (empty text if missing)
    instructions = recipe["Instructions"] or ""  # the cooking steps (empty text if missing)
    text = title + ". " + ingredients + " " + instructions  # glue the three parts into one text
    documents.append(text)  # add this text at the end of the list

print(f"Loaded {len(documents)} documents")  # show how many recipes were loaded

# --- 3. Three quick statistics ---
n_docs = len(documents)  # number of documents
n_tokens = 0  # token counter, starts at zero
for doc in documents:  # go through each document
    n_tokens += len(doc.split())  # split on spaces and add the number of pieces to the counter
avg_tokens = n_tokens / n_docs  # average number of tokens per document
print(f"{n_docs} documents, {n_tokens} tokens, {avg_tokens:.0f} tokens/doc on average")  # print the 3 statistics
