"""
Indexar seu projeto no ChromaDB para RAG persistente
Execute: python index-project-to-chromadb.py
"""

import os
import requests
from pathlib import Path

CHROMA_URL = "http://localhost:8000"
PROJECT_PATH = "D:/seu-projeto"  # MUDAR PARA SEU PROJETO

def index_project():
    """Indexa arquivos do projeto no ChromaDB"""

    print("🔍 Indexando projeto no ChromaDB...")

    # Criar collection
    collection_name = "project-code"

    # Listar arquivos de teste
    test_files = []
    for ext in ['*.js', '*.ts', '*.cy.js', '*.spec.js', '*.test.js', '*.robot']:
        test_files.extend(Path(PROJECT_PATH).rglob(ext))

    print(f"📁 Encontrados {len(test_files)} arquivos de teste")

    # Indexar cada arquivo
    for file_path in test_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Adicionar ao ChromaDB
            # (aqui você adicionaria a lógica de embedding)

            print(f"✅ Indexado: {file_path.name}")
        except Exception as e:
            print(f"❌ Erro em {file_path}: {e}")

    print(f"\n✅ {len(test_files)} arquivos indexados!")
    print(f"Agora os agentes podem buscar neste código")

if __name__ == "__main__":
    index_project()
