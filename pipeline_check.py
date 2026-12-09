from transformers import pipeline  # the all-in-one tool: tokenizer + model + post-processing

# --- 1. Create the sentiment pipeline ---
clf = pipeline("sentiment-analysis",  # the task: positive or negative
               model="distilbert-base-uncased-finetuned-sst-2-english")  # the checkpoint to use (downloaded the first time)

# --- 2. Examples: one from the teacher, three from my corpus ---
examples = [  # start of the list of texts
    "This module is surprisingly useful.",  # example from the teacher
    "Darkest Chocolate Cake With Red Wine Glaze",  # a recipe title from my corpus
    "Pot Roast in Rich Gravy",  # another recipe title from my corpus
    "Beat eggs with 1/2 teaspoon salt until smooth but not frothy.",  # a sentence from the instructions
]  # end of the list

# --- 3. Run the model on each text ---
for text in examples:  # go through the texts one by one
    result = clf(text, truncation=True)  # get the prediction; cut the text if it is too long for the model
    print(f"{result[0]['label']:>8} ({result[0]['score']:.3f}) {text[:80]}")  # print label, confidence score and the start of the text
