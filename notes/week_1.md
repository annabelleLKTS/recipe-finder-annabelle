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
(to be filled in Step 5)
