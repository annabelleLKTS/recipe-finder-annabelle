# Recipe Finder

A search app that finds you recipes with the ingredients you give it.

## Corpus
- Source: Food Ingredients and Recipes (Epicurious, via Kaggle) - https://huggingface.co/datasets/Hieu-Pham/kaggle_food_recipes
- Size: ~13,500 recipes
- Licence: CC BY-SA 3.0
- Why I chose it: Recipes are short, clear English texts with titles, ingredients and instructions. It is a good size for a search project and it is light enough to run on my laptop.

## Setup

    git clone https://github.com/annabelleLKTS/recipe-finder-annabelle.git
    cd recipe-finder-annabelle
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python baseline_search.py "chocolate cake"

To use the local LLM, install Ollama (ollama.com) and run `ollama pull qwen2.5:1.5b`, then `python llm_check.py`.

## Week 1 Progress
This week, I set up my GitHub repository, a virtual environment, and a local LLM (qwen2.5:1.5b) with Ollama. I chose a corpus of about 13,500 English recipes from Epicurious, because recipes are short and clear texts that are easy to search. I wrote a script that loads the corpus and prints statistics (13,501 documents, 249 tokens per document on average), and a TF-IDF search baseline. One specific issue: the query "a light meal without meat" returned only meat dishes, like "Beef Stew" and "Rib Eye Roast", because TF-IDF ignores the negation "without" and simply matches the word "meat". I will compare this result with semantic search in Week 6.
