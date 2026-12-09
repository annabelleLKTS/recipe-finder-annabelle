# Week 2 Notes

## Step 1 - Subword tokenization (distilbert-base-uncased)

A. Which corpus words got split into pieces, and why?
Several food words were split: "miso" -> mis ##o, "acorn" -> ac ##orn, "panzanella" -> pan ##zan ##ella, "torte" -> tor ##te and "preheat" -> pre ##hea ##t. These words are rare in the general English texts the tokenizer was built on, and some are foreign words (Japanese, Italian), so they are not in its vocabulary. The tokenizer builds them from smaller, more frequent pieces. "Spiced" became spice ##d, so the base word is known and the suffix is added separately.

B. Why is the number of tokens higher than the number of words?
I counted words with .split(), which only cuts on spaces. The tokenizer also splits rare words into subwords and separates punctuation and symbols. For example, "Miso-Butter" is one word but four tokens (mis, ##o, -, butter), and "350°F." gives four tokens (350, ##°, ##f, .).

C. Why is the number of ids different from the number of tokens?
There are always two more ids than tokens. The tokenizer adds two special tokens: [CLS] (id 101) at the start and [SEP] (id 102) at the end. tokenize() does not show them, but encode() adds them because the model needs them.

## Step 2 - First pipeline (sentiment analysis)

Results:
- "This module is surprisingly useful." -> POSITIVE (0.999)
- "Darkest Chocolate Cake With Red Wine Glaze" -> NEGATIVE (0.798)
- "Pot Roast in Rich Gravy" -> POSITIVE (0.995)
- "Beat eggs with 1/2 teaspoon salt until smooth but not frothy." -> NEGATIVE (0.852)

Observations: Recipes are not opinions, so they should be neutral. But the model only has two labels, so it must choose POSITIVE or NEGATIVE, and it is very confident. It was fine-tuned on movie reviews (SST-2), so it reads words with their movie-review meaning: "darkest" sounds negative (but here it means dark chocolate), "rich" sounds positive, and "beat" and "not" sound negative (but "beat eggs" is just a cooking step). Sentiment analysis is not useful for my project.

### What does truncation do?
A model can only read a limited number of tokens: DistilBERT reads at most 512 tokens. With truncation=True, a text that is too long is cut, and the model only reads the first 512 tokens. Without it, a text that is too long makes the program crash with an error. We should include it for my corpus, because some recipes are long and one word often gives several tokens (see Step 1). The drawback is that the model never sees the end of a long text, so it can miss important information.

## Step 3 - Enriching my corpus (zero-shot classification)

Pipeline: zero-shot-classification with valhalla/distilbart-mnli-12-1, on a random sample of 30 recipes (seed 42).
Labels: dessert, main dish, side dish, salad, soup, drink.

### Version 1: full recipe text (results/zero_shot_v1_full_text.csv)
The results were bad: about 10 correct out of 30. 21 recipes were classified as "drink", even "Big Red Slow-Cooker Pulled Pork", "Grilled Rosemary Chicken" and "Wild Arugula Salad". The scores were very low (around 0.2-0.3), close to random with six labels (1/6 = 0.17). I think the model was confused by the ingredient lists, which are full of liquids (water, juice, milk, wine) and are written in a Python list format.

### Version 2: title only + template "This recipe is a {}." (results/zero_shot_v2_title.csv)
The results are much better: about 18 correct out of 30, with high scores when the model is right (salad 0.993, cookies 0.983, cocktail 0.999).

What the model got right: desserts (cookies, pie, mousse, cakes), drinks (smoothie, cocktail), the salad, and main dishes like pulled pork, rib-eye steaks and pasta.

Mistakes:
1. One word in the title misleads the model. "Espresso Sambuca Tapioca Pudding" was classified as a drink (0.664) because of "espresso" and "sambuca", but it is a dessert. "Rosemary Citrus Miso-Rubbed Turkey" was also a drink (0.616), probably because of "citrus".
2. Some categories are missing. "High Honey-Sriracha Popcorn" (a snack) and "Gluten-Free Banana-Almond Pancakes" (a breakfast) were classified as drinks, and "Eggplant Bruschette" (an appetizer) as a soup. The model must choose one of my six labels, even when none fits.
3. The model confuses main dishes and side dishes: "Grilled Rosemary Chicken" and "Mexican Chicken Sliders" (0.933) were classified as side dishes.

### Version 3: changing one label name ("drink" -> "beverage") (results/zero_shot_v3_beverage.csv)
I expected "beverage" to be more precise than "drink", so I thought there would be fewer false drinks. My hypothesis was wrong: the results got worse. 17 recipes were classified as "beverage" (instead of 10 as "drink"), and only about 14 out of 30 were correct (instead of about 18). Some recipes that were correct became wrong: "Big Red Slow-Cooker Pulled Pork" and "Cavatappi with Tomatoes, Arugula, and Ricotta" changed from "main dish" to "beverage". The wrong ones stayed wrong, sometimes with a higher score ("High Honey-Sriracha Popcorn": 0.480 -> 0.826).
Conclusion: zero-shot is very sensitive to the label names. Changing one word changed many predictions, and not in the direction I expected. I kept Version 2 ("drink") as my final results in results/zero_shot_sample.csv.

## Step 4 - Model card of valhalla/distilbart-mnli-12-1

1. Who uploaded it, and what base model was it built from?
It was uploaded by the user account "valhalla", not by a big company, and the page does not give a real name. It is a distilled version of facebook's bart-large-mnli: it copies alternating layers from bart-large-mnli (12 encoder layers, 1 decoder layer) and is then fine-tuned again.

2. What data was it fine-tuned on? Is it similar to my corpus?
It was fine-tuned on MNLI (Multi-Genre Natural Language Inference, part of the GLUE benchmark). MNLI contains pairs of sentences from genres like fiction, government texts, conversations and travel guides. It is not similar to my corpus: there are no recipes, so the model does not know cooking words well ("sambuca", "granita", "bruschette"). This mismatch can explain some of my Step 3 mistakes.

3. What is its license? Could I ship it in a commercial product?
The card does not state any license. Without a license, I cannot know if commercial use is allowed, so I would not ship it in a commercial product without checking first.

4. One limitation
The card does not document limitations, biases or intended use. It only describes the distillation method and the scores. It does show a trade-off: on MNLI, distilbart-mnli-12-1 gets 87.08 accuracy, while the bigger bart-large-mnli gets 89.9. So it is a bit less accurate, but much smaller and faster.
