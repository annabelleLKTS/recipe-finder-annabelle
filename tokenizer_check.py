from transformers import AutoTokenizer  # tool that loads the right tokenizer for a given model

# --- 1. Load the tokenizer ---
tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased")  # download the tokenizer of this model (first time only)

# --- 2. Three real sentences from my corpus ---
sentences = [  # start of the list of sentences
    "Miso-Butter Roast Chicken With Acorn Squash Panzanella",  # a recipe title
    "Spiced Chocolate Torte Wrapped in Chocolate Ribbons",  # another recipe title
    "Position rack in center of oven and preheat to 350°F.",  # a sentence from the instructions
]  # end of the list

# --- 3. Tokenize each sentence ---
for sentence in sentences:  # go through the sentences one by one
    words = sentence.split()  # naive split on spaces (like in week 1)
    tokens = tokenizer.tokenize(sentence)  # real split into subword tokens
    ids = tokenizer.encode(sentence)  # turn the sentence into token numbers (ids)
    print(repr(sentence))  # print the sentence between quotes
    print(f"  {len(words)} words -> {len(tokens)} tokens: {tokens}")  # number of words, number of tokens, and the tokens
    print(f"  ids: {ids}")  # the list of ids
    print()  # empty line, to make the output easier to read

# --- 4. Vocabulary size ---
print(f"Vocabulary size: {tokenizer.vocab_size}")  # how many different pieces the tokenizer knows
