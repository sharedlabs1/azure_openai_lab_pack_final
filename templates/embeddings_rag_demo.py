from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
import os, argparse, math

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://cognitiveservices.azure.com/.default"
)
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
chat_deploy = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-35-turbo")
embed_deploy = os.getenv("AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT", "text-embedding-3-large")

chat = OpenAI(base_url=f"{endpoint}/openai/v1/", api_key=token_provider)
emb  = OpenAI(base_url=f"{endpoint}/openai/v1/", api_key=token_provider)

def load_corpus(corpus_dir):
    docs = []
    for name in sorted(os.listdir(corpus_dir)):
        path = os.path.join(corpus_dir, name)
        if os.path.isfile(path) and name.lower().endswith(('.txt', '.md')):
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                docs.append({"id": name, "text": f.read()})
    return docs

def embed_texts(texts):
    resp = emb.embeddings.create(model=embed_deploy, input=texts)
    return [d.embedding for d in resp.data]

def cosine(a, b):
    dot = sum(x*y for x, y in zip(a, b))
    na = math.sqrt(sum(x*x for x in a))
    nb = math.sqrt(sum(y*y for y in b))
    if na * nb == 0: return 0.0
    return dot / (na * nb)

def retrieve(query_vec, vectors, top_k=2):
    scored = [(i, cosine(query_vec, v)) for i, v in enumerate(vectors)]
    scored.sort(key=lambda t: t[1], reverse=True)
    return [idx for idx, _ in scored[:top_k]]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", required=True)
    parser.add_argument("--corpus", default="sample_corpus")
    args = parser.parse_args()

    docs = load_corpus(args.corpus)
    if not docs:
        raise SystemExit("No docs found in sample_corpus")

    corpus_texts = [d["text"] for d in docs]
    corpus_vecs = embed_texts(corpus_texts)

    qvec = embed_texts([args.query])[0]
    idxs = retrieve(qvec, corpus_vecs, top_k=2)
    context = "\n\n".join(docs[i]["text"] for i in idxs)

    resp = chat.chat.completions.create(
        model=chat_deploy,
        messages=[
            {"role":"system","content":"Answer using the provided context. If unknown, say you are not sure."},
            {"role":"user","content": f"Context:\n{context}\n\nQuestion: {args.query}"}
        ],
    )
    print(resp.choices[0].message.content)

if __name__ == "__main__":
    main()
