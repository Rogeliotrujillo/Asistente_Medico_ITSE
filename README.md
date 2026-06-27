# Asistente de Orientación Médica Universitaria

Asistente virtual basado en RAG (Retrieval-Augmented Generation) que responde preguntas médicas utilizando 6 libros de texto universitarios.

## Tecnologías

- **Frontend**: Reflex (Python)
- **Backend**: FastAPI
- **Base de datos vectorial**: ChromaDB
- **Embeddings**: sentence-transformers (all-MiniLM-L6-v2)
- **IA**: Google Gemini (gemini-2.5-flash-lite)

## Instalación

```bash
# Clonar repositorio
git clone https://github.com/TU_USUARIO/Asistente_Medico_ITSE.git
cd Asistente_Medico_ITSE

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Instalar dependencias
pip install -r requirements.txt

# Indexar libros
python indexar.py

Ejecutar: 
Terminal 1 — Backend:
uvicorn backend:app --host 0.0.0.0 --port 8001 --reload
o tambien: uvicorn backend:app --host 127.0.0.1 --port 8001


Terminal 2 — Frontend:
reflex run
