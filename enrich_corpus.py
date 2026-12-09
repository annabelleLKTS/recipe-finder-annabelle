import os  # tools to work with folders
import random  # tools to pick things at random
import pandas as pd  # tools to build tables and save them as CSV
from transformers import pipeline  # the all-in-one Hugging Face tool

# --- 1. My categories and the zero-shot model ---
LABELS = ["dessert", "main dish", "side dish", "salad", "soup", "drink"]  # the categories I invented
SAMPLE_SIZE = 30  # how many recipes to classify
classifier = pipeline("zero-shot-classification", model="valhalla/distilbart-mnli-12-1")  # load the model once

# --- 2. The function (reusable later in the web app) ---
def classify_recipe(text, labels=LABELS):  # takes a text and a list of labels (LABELS by default)
    result = classifier(text, candidate_labels=labels,  # ask the model to score every label
                        hypothesis_template="This recipe is a {}.")  # the sentence tested for each label, e.g. "This recipe is a soup."
    return result["labels"][0], result["scores"][0]  # labels are sorted best first: return the best one and its score

# --- 3. This part runs only when I launch this file directly ---
if __name__ == "__main__":  # skipped when another file imports classify_recipe
    from load_corpus import documents, ds  # load the recipes (texts + original dataset)

    # --- 4. Pick 30 random recipes ---
    random.seed(42)  # fix the randomness: same 30 recipes every time
    sample_indices = random.sample(range(len(documents)), SAMPLE_SIZE)  # 30 random recipe numbers

    # --- 5. Classify each recipe, using only its title ---
    rows = []  # empty list: one row per recipe
    for n, i in enumerate(sample_indices, start=1):  # go through the 30 recipes, counting from 1
        title = ds[i]["Title"]  # get the recipe title from the original dataset
        category, score = classify_recipe(title)  # predict the category from the title only
        rows.append({"index": i, "title": title, "category": category, "score": round(score, 3)})  # save one row
        print(f"{n}/{SAMPLE_SIZE}  {category:>10} ({score:.3f})  {title}")  # show progress

    # --- 6. Save the results as a CSV file ---
    os.makedirs("results", exist_ok=True)  # create the results/ folder (no error if it already exists)
    pd.DataFrame(rows).to_csv("results/zero_shot_sample.csv", index=False)  # turn the rows into a table and save it
    print("Saved to results/zero_shot_sample.csv")  # confirm it worked
