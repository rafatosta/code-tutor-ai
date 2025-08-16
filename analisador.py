import os
import numpy as np
import ollama
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# =========================
# CONFIGURAÇÕES
# =========================
PROJECT_PATH = "./exemplos/class_example"   # caminho do diretório do projeto
OLLAMA_MODEL = "gemma3"            # modelo do Ollama
FILE_EXTENSIONS = [".java"]        # extensões de arquivo a analisar
SEARCH_MODE = "tfidf"              # "tfidf" (rápido, leve, sem dependência de embeddings) ou "faiss" (mais semântico e preciso)

# Configurações de chunks
CHUNK_SIZE = 800
CHUNK_OVERLAP = 100
TOP_K = 3

# Modelo de embeddings (se usar FAISS)
EMBED_MODEL = "all-MiniLM-L6-v2"

# =========================
# FUNÇÕES AUXILIARES
# =========================
def carregar_arquivos(project_path, extensions):
    """Carrega todos os arquivos com as extensões informadas."""
    docs = []
    for root, _, files in os.walk(project_path):
        for f in files:
            if any(f.endswith(ext) for ext in extensions):
                path = os.path.join(root, f)
                with open(path, "r", encoding="utf-8") as file:
                    docs.append((path, file.read()))
    return docs

def dividir_em_chunks(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """Divide texto em pedaços com sobreposição."""
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

# =========================
# INDEXAÇÃO TF-IDF
# =========================
def criar_indice_tfidf(docs):
    chunks = []
    for path, content in docs:
        partes = dividir_em_chunks(content)
        for parte in partes:
            chunks.append(f"Arquivo: {path}\n{parte}")
    vectorizer = TfidfVectorizer()
    matriz = vectorizer.fit_transform(chunks)
    return vectorizer, matriz, chunks

def buscar_contexto_tfidf(query, vectorizer, matriz, chunks, top_k=TOP_K):
    q_vec = vectorizer.transform([query])
    sim = cosine_similarity(q_vec, matriz).flatten()
    indices = sim.argsort()[-top_k:][::-1]
    return "\n\n".join([chunks[i] for i in indices])

# =========================
# INDEXAÇÃO FAISS
# =========================
def criar_indice_faiss(docs, embedder):
    import faiss
    vectors = []
    chunks = []
    for path, content in docs:
        partes = dividir_em_chunks(content)
        for parte in partes:
            chunks.append(f"Arquivo: {path}\n{parte}")
            vectors.append(embedder.encode(parte))
    vectors = np.array(vectors).astype("float32")
    dimension = vectors.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(vectors)
    return index, chunks

def buscar_contexto_faiss(query, index, chunks, embedder, top_k=TOP_K):
    q_vec = embedder.encode([query]).astype("float32")
    D, I = index.search(q_vec, top_k)
    return "\n\n".join([chunks[i] for i in I[0]])

# =========================
# CONSULTA AO LLM
# =========================
def perguntar(query, modelo, search_mode, search_data):
    if search_mode == "tfidf":
        contexto = buscar_contexto_tfidf(query, *search_data)
    else:
        index, chunks, embedder = search_data
        contexto = buscar_contexto_faiss(query, index, chunks, embedder)
    
    prompt = f"""
Você é um tutor de programação.
Aqui estão trechos relevantes do código carregado:

{contexto}

Pergunta do aluno: {query}

Responda de forma clara, explicando os conceitos de programação e boas práticas.
"""
    resposta = ollama.chat(
        model=modelo,
        messages=[{"role": "user", "content": prompt}]
    )
    return resposta["message"]["content"]

# =========================
# PIPELINE PRINCIPAL
# =========================
def main():
    print("Carregando arquivos do projeto...")
    docs = carregar_arquivos(PROJECT_PATH, FILE_EXTENSIONS)
    print(f"Arquivos carregados: {len(docs)}")

    if SEARCH_MODE == "tfidf":
        print("Criando índice TF-IDF...")
        vectorizer, matriz, chunks = criar_indice_tfidf(docs)
        search_data = (vectorizer, matriz, chunks)
    else:
        print("Criando índice FAISS + embeddings...")
        from sentence_transformers import SentenceTransformer
        embedder = SentenceTransformer(EMBED_MODEL)
        index, chunks = criar_indice_faiss(docs, embedder)
        search_data = (index, chunks, embedder)

    print("Código carregado e indexado. Você pode começar a fazer perguntas!")
    
    while True:
        pergunta = input("\nDigite sua pergunta (ou 'sair'): ")
        if pergunta.lower() == "sair":
            break
        resposta = perguntar(pergunta, OLLAMA_MODEL, SEARCH_MODE, search_data)
        print("\n🤖 Resposta do modelo:\n")
        print(resposta)

if __name__ == "__main__":
    main()
