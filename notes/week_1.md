# Week 1 Notes

## Baseline: TF-IDF search

### Good query: "eggs cheese tomatoes"
The results are relevant. All five recipes contain tomatoes, and most of them also contain cheese or eggs (for example "Stir-Fried Egg and Tomato" and "Baked Garden Tomatoes with Cheese"). TF-IDF works well when the query uses the exact words of the recipes, like a list of ingredients.

### Mixed query: "chocolate cake"
Results 1 to 4 are chocolate cakes, which is good. But result 5 is "Angel Wings", which is not a chocolate cake. It only appears because its text contains the words "cake" and "chocolate" many times.

### Bad query: "a light meal without meat"
The results are very bad: "Pot Roast in Rich Gravy", "Braised Beef and Onions", "Rib Eye Roast" and "Beef Stew" are all meat dishes. TF-IDF does not understand the negation "without": it simply matches the word "meat". Also, the word "meal" matched "matzo meal" (a kind of flour), so the system cannot tell two meanings of the same word apart. It does not understand "light" either.

These queries will be reused in Week 6 to compare the baseline with semantic search.

## Time capsule (LLM without my corpus)

Model: qwen2.5:1.5b (Ollama, local)

Question: In the Epicurious recipe "Miso-Butter Roast Chicken With Acorn Squash Panzanella", what are the main ingredients and what is the first step?

Answer from the model (summary): It listed boneless, skinless chicken thighs and drumsticks, miso paste, butter, acorn squash, olive oil, fresh herbs (thyme, rosemary, bay leaves), red pepper flakes, lemon, salt and black pepper. It said the first step is "Preheat the oven to 425°F (220°C)."

What the real recipe says: The recipe uses a whole chicken (3½–4 lb), not boneless thighs and drumsticks. The first step is to season and tie the chicken and let it rest at room temperature, not to preheat the oven.

Conclusion: The model hallucinated a plausible recipe because it has never seen my corpus. In Week 5, RAG will give it the real recipe text, and I will compare the two answers.

## Other observation
When I asked the model to "explain TF-IDF in two sentences", it wrote five sentences, and it said that term frequency is divided by the total number of documents. This is wrong: it is divided by the total number of words in the document.
