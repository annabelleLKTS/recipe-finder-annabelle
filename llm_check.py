import ollama  # library that lets Python talk to the Ollama program

response = ollama.chat(  # send a conversation to the model and wait for the answer
    model="qwen2.5:1.5b",  # the small local model we downloaded
    messages=[{"role": "user", "content": "Explain TF-IDF in two sentences."}],  # one message, written by me (the user)
)  # end of the call

print(response["message"]["content"])  # open the "message" part, then print its text ("content")
