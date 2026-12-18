# Análise de Segurança Defensiva com Hermes Agent (SQL Injection)

Projeto prático desenvolvido com auxílio do **Hermes Agent** (configurado com a API do **Google Gemini**) para identificar, analisar e remediar uma vulnerabilidade de **SQL Injection** num script Python (`app.py`).

## Objetivo
Simular um fluxo real de segurança defensiva em ambiente local:
1. Configurar o ambiente de desenvolvimento com **VS Code** e **Hermes Agent**.
2. Criar um script Python propositalmente vulnerável (`app.py`).
3. Utilizar o agente de IA para realizar a análise técnica da falha e o mapeamento no framework **MITRE ATT&CK**.
4. Aplicar a remediação recomendada utilizando **consultas parametrizadas (Prepared Statements)** e gerenciamento seguro de conexão.

## Tecnologias Utilizadas
- **Python 3** (`sqlite3`)
- **VS Code**
- **Hermes Agent** (integrado à API do Google Gemini)
- **MITRE ATT&CK Framework**

## Vulnerabilidade Identificada
- **Tipo:** SQL Injection (SQLi)
- **Severidade:** Crítica
- **Mapeamento MITRE ATT&CK:** `T1190` – *Exploit Public-Facing Application* (Tática: *Initial Access*)
- **Causa:** Concatenação direta da entrada do usuário (`nome_usuario`) na query SQL via *f-string*, permitindo manipulação da lógica da consulta (ex.: `' OR '1'='1` ou `UNION SELECT`).

### Código Antes (Vulnerável)
```python
import sqlite3

def buscar_usuario(nome_usuario):
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()

    # FALHA PROPOSITAL: concatenação direta via f-string
    query = f"SELECT id, nome, email FROM usuarios WHERE nome = '{nome_usuario}'"
    cursor.execute(query)

    resultado = cursor.fetchall()
    conn.close()
    return resultado