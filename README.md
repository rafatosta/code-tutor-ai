# 🎓 Code Tutor AI

Um **analisador de projetos de programação com foco em aprendizagem**.  
O aluno pode carregar um diretório contendo código-fonte e fazer perguntas ao sistema.  
O modelo de linguagem (via **Ollama** + **LLM local**) responde utilizando o contexto do código, ajudando o estudante a **entender conceitos de programação e boas práticas de desenvolvimento**.  

👉 Atualmente o projeto está **inicialmente configurado para Java (POO)**, mas a estrutura é genérica e pode ser expandida para **outras linguagens** (Python, C, C++, JavaScript, etc.).

---

## 🚀 Funcionalidades
- Leitura automática de todos os arquivos de código em um projeto.  
- Inicialmente configurado para **arquivos `.java`**.  
- Divisão do código em **chunks** para facilitar análise contextual.  
- Suporte a dois modos de busca:  
  - **TF-IDF** (rápido, leve, sem dependência de embeddings).  
  - **FAISS + Embeddings** (mais semântico e preciso).  
- Perguntas interativas ao modelo de linguagem via terminal.  
- Foco educacional: não dá respostas prontas, mas explica conceitos e estrutura.  

---

## ⚙️ Pré-requisitos
- Python 3.9+  
- [Ollama](https://ollama.com/) instalado e rodando localmente  
- Dependências Python (instalar com `pip`):  
  ```bash
  pip install -r requirements.txt
  ```


## Estrutura do projeto

```bash
code-tutor-ai/
│── analisador.py        # Script principal
│── README.md            # Documentação
│── requirements.txt     # Dependências
│── exemplos/            # Projetos de exemplo (Java no início)
│── data/                # Índices e embeddings gerados
```

## Como usar

1. Ajuste as configurações no topo do arquivo analisador.py:
```bash
PROJECT_PATH = "meu_projeto_java"
OLLAMA_MODEL = "llama3"
FILE_EXTENSIONS = [".java"]   # futuramente incluir .py, .cpp, .js, etc.
SEARCH_MODE = "tfidf"         # ou "faiss"
```

2. Execute o script:
```bash
python analisador.py
```

3. Interaja com o tutor:
```bash
Digite sua pergunta (ou 'sair'): Onde está implementado o padrão Singleton?
```


## Exemplos de perguntas (Java)

- "Quais classes implementam herança neste projeto?"
- "Onde o projeto aplica encapsulamento?"
- "Explique o uso de interfaces nesse código."
- "Como funciona o polimorfismo neste projeto?"
- "Esse projeto segue o padrão MVC? Onde estão as camadas?"
- "Mostre um exemplo de sobrescrita de métodos."

## Expansão futura

O Code Tutor AI será expandido para outras linguagens, com perfis educacionais adaptados a cada contexto:

- Python → decoradores, tipagem dinâmica, módulos e POO.
- C → ponteiros, structs, gerenciamento manual de memória.
- C++ → herança múltipla, templates, RAII.
- JavaScript → callbacks, promises, async/await, manipulação de DOM.
- C# → LINQ, delegates, async streams.

Outras melhorias previstas:
- Suporte multilíngue (português/inglês).
- Interface web para uso em sala de aula.
- Exportação de relatórios com histórico de perguntas/respostas do aluno.
- Perfis de dificuldade (iniciante, intermediário, avançado).