# Templates para Novos Agentes

Esta pasta contém templates base para criar novos agentes de automação QA em diferentes linguagens.

## Templates Disponíveis

### 1. Python Template
**Localização:** Veja `agents/python-qa/` (agente completo como referência)

**Arquivos:**
- `agent.py` - Lógica principal com integração LLM
- `tools.py` - Ferramentas de manipulação de arquivos/comandos
- `memory.py` - Sistema de memória persistente
- `cli.py` - Interface CLI interativa
- `requirements.txt` - Dependências Python

### 2. C# Template
**Localização:** `csharp-template/`

**Arquivos:**
- `Agent.cs` - Lógica principal
- `Tools.cs` - Ferramentas e utilitários
- `MemoryManager.cs` - Sistema de memória (TODO)
- `*.csproj` - Arquivo de projeto .NET (TODO)

**Como usar:**
```bash
# Copiar template
cp -r agents/_templates/csharp-template agents/meu-agente-csharp

# Editar e implementar
cd agents/meu-agente-csharp
# Implementar MemoryManager.cs
# Criar arquivo .csproj
# Adicionar lógica específica
```

### 3. Java Template
**Localização:** `java-template/`

**Arquivos:**
- `Agent.java` - Lógica principal
- `ToolExecutor.java` - Ferramentas (TODO)
- `MemoryManager.java` - Sistema de memória (TODO)
- `pom.xml` - Maven config (TODO)

**Como usar:**
```bash
# Copiar template
cp -r agents/_templates/java-template agents/meu-agente-java

# Estruturar projeto Maven
cd agents/meu-agente-java
mkdir -p src/main/java/com/qa/agents
mv *.java src/main/java/com/qa/agents/

# Criar pom.xml
# Implementar classes faltantes
```

### 4. Dockerfile Template
**Arquivo:** `Dockerfile.template`

Contém templates comentados para:
- Python
- C# (.NET)
- Java (Maven)
- Node.js/TypeScript

**Como usar:**
```bash
cp agents/_templates/Dockerfile.template agents/meu-agente/Dockerfile
# Descomentar a seção relevante
# Ajustar conforme necessário
```

## Estrutura Padrão de um Agente

Todo agente deve seguir esta estrutura:

```
meu-agente/
├── Agent.*              # Classe principal do agente
├── Tools.*              # Ferramentas (read, write, edit, run_command, etc)
├── Memory.*             # Sistema de memória persistente
├── CLI.*                # Interface de linha de comando (opcional)
├── Dockerfile           # Container Docker
├── [package file]       # requirements.txt, pom.xml, *.csproj, package.json
├── README.md            # Documentação
└── memories/            # Pasta para armazenar memórias (criada automaticamente)
```

## Funcionalidades Obrigatórias

Todo agente DEVE implementar:

### 1. Integração com Ollama
- Fazer chamadas HTTP para `http://localhost:11434/api/chat`
- Enviar mensagens no formato correto
- Processar respostas do LLM

### 2. Sistema de Ferramentas (Tools)
Implementar no mínimo:
- `read_file(file_path)` - Ler arquivos
- `write_file(file_path, content)` - Escrever arquivos
- `edit_file(file_path, old_text, new_text)` - Editar arquivos
- `run_command(command)` - Executar comandos shell
- `list_directory(directory, pattern)` - Listar arquivos
- `search_files(pattern, file_pattern)` - Buscar em arquivos

### 3. Sistema de Memória
Implementar comandos:
- `#add memory <texto>` - Adicionar preferência
- `#list memories` - Listar memórias
- `#remove memory <id>` - Remover memória
- `#clear memories` - Limpar todas

### 4. Loop de Conversação
- Aceitar input do usuário
- Enviar para LLM
- Detectar chamadas de ferramentas (formato JSON)
- Executar ferramentas
- Retornar resultados
- Repetir até tarefa completa ou max iterations

### 5. Segurança
- **Workspace isolation**: Apenas acesso a arquivos dentro do workspace
- **Path validation**: Prevenir directory traversal attacks
- **Command sanitization**: Validar comandos antes de executar

## Formato de Tool Call (JSON)

Todos os agentes devem usar este formato:

```json
{
  "tool": "nome_da_ferramenta",
  "arguments": {
    "arg1": "valor1",
    "arg2": "valor2"
  },
  "reasoning": "Explicação do porquê está usando esta ferramenta"
}
```

## System Prompt Padrão

Todo agente deve incluir no system prompt:

```
You are an autonomous QA automation agent with the ability to execute actions.

[MEMÓRIAS PERSISTENTES AQUI]

IMPORTANT: You can use tools to interact with the file system and execute commands.

AVAILABLE TOOLS:
[LISTA DE FERRAMENTAS]

HOW TO USE TOOLS:
When you need to use a tool, respond ONLY with a JSON object...

IMPORTANT RULES:
- When using a tool, respond with ONLY the JSON tool call, no other text
- After receiving tool results, analyze them and decide next action
- If task is complete, respond with normal text starting with "DONE:"
```

## Checklist para Novo Agente

Ao criar um novo agente, verificar:

- [ ] Copiar template base
- [ ] Implementar `Agent.*` com integração Ollama
- [ ] Implementar `Tools.*` com 6 ferramentas básicas
- [ ] Implementar `Memory.*` com comandos de memória
- [ ] Criar Dockerfile
- [ ] Criar arquivo de dependências (requirements.txt, pom.xml, etc)
- [ ] Criar README.md com documentação
- [ ] Testar localmente
- [ ] Adicionar ao docker-compose.yml (se necessário)
- [ ] Criar Modelfile do Ollama (se usar modelo específico)
- [ ] Documentar exemplos de uso

## Exemplo de Uso

### Criar Novo Agente TypeScript

```bash
# 1. Criar pasta
mkdir agents/typescript-playwright

# 2. Criar arquivos base
cd agents/typescript-playwright

# 3. Implementar
touch agent.ts tools.ts memory.ts cli.ts
touch package.json tsconfig.json

# 4. Instalar dependências
npm init -y
npm install axios @types/node

# 5. Implementar código
# ... código aqui ...

# 6. Criar Dockerfile
cp ../_ agents/_templates/Dockerfile.template ./Dockerfile
# Descomentar seção Node.js/TypeScript

# 7. Testar
npm run build
node dist/cli.js

# 8. Documentar
touch README.md
# Preencher README
```

## Recursos Adicionais

### Dependências Comuns

**Python:**
```txt
requests>=2.31.0
```

**C#:**
```xml
<PackageReference Include="System.Net.Http.Json" Version="8.0.0" />
```

**Java (Maven):**
```xml
<dependency>
    <groupId>com.google.code.gson</groupId>
    <artifactId>gson</artifactId>
    <version>2.10.1</version>
</dependency>
```

**Node.js:**
```json
"dependencies": {
  "axios": "^1.6.0"
}
```

## Contribuindo com Novos Templates

Se você criar um template para uma nova linguagem:

1. Adicionar pasta em `agents/_templates/[linguagem]-template/`
2. Implementar todos os arquivos necessários
3. Adicionar documentação neste README
4. Criar PR ou compartilhar com a equipe

## Dúvidas?

Consulte:
- `docs/HOW-TO-ADD-NEW-AGENT.md` - Guia passo-a-passo completo
- `agents/python-qa/` - Implementação de referência completa
- `agents/README.md` - Visão geral dos agentes
