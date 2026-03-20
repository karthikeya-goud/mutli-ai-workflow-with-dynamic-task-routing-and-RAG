import ollama
# ollama pull mistral:7b
def call_llm(prompt):

    res = ollama.generate(
        model="mistral:7b",
        prompt="Tell about the tajmahal"
    )


    return res["response"]



# ollama pull nomic-embed-text
# ollama pull mxbhai-embed-large

def embeddings(docs:list[str])->list[float]:
    embeddings = [ollama.embeddings(
        model="nomic-embed-text",
        prompt=d
    )['embedding']
    for d in docs ]


    return embeddings