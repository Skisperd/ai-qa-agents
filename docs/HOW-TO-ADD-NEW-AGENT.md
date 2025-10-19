# Como Adicionar um Novo Agente

Guia completo passo-a-passo para criar novos agentes de automação QA no projeto.

## Índice

1. [Pré-requisitos](#pré-requisitos)
2. [Visão Geral](#visão-geral)
3. [Passo 1: Planejamento](#passo-1-planejamento)
4. [Passo 2: Criar Estrutura](#passo-2-criar-estrutura)
5. [Passo 3: Implementar Agente](#passo-3-implementar-agente)
6. [Passo 4: Implementar Ferramentas](#passo-4-implementar-ferramentas)
7. [Passo 5: Sistema de Memória](#passo-5-sistema-de-memória)
8. [Passo 6: Docker](#passo-6-docker)
9. [Passo 7: Modelfile Ollama](#passo-7-modelfile-ollama-opcional)
10. [Passo 8: Testes](#passo-8-testes)
11. [Passo 9: Documentação](#passo-9-documentação)
12. [Exemplos Práticos](#exemplos-práticos)

---

## Pré-requisitos

Antes de começar, certifique-se de ter:

- ✅ Conhecimento da linguagem que vai usar (C#, Java, Python, etc)
- ✅ Docker e Docker Compose instalados
- ✅ Ollama rodando (se for usar LLMs)
- ✅ Entendimento básico de REST APIs
- ✅ Familiaridade com a estrutura do projeto

## Visão Geral

Um agente completo consiste em:

```
meu-agente/
├── Agent.*              # Lógica principal (orquestração LLM + Tools)
├── Tools.*              # Ferramentas de automação
├── Memory.*             # Sistema de memória persistente
├── CLI.* (opcional)     # Interface de linha de comando
├── Dockerfile           # Containerização
├── [package-file]       # requirements.txt, pom.xml, *.csproj, package.json
├── memories/            # Pasta de dados (criada automaticamente)
└── README.md            # Documentação
```

**Tempo estimado:** 4-8 horas (dependendo da linguagem)

---

## Passo 1: Planejamento

### 1.1 Defina o Propósito

Responda:
- Qual problema este agente resolve?
- Qual tecnologia/framework ele vai automatizar?
- Quem vai usar este agente?

**Exemplo:**
```
Agente: csharp-selenium-agent
Propósito: Automação de testes web com Selenium WebDriver em C#
Usuários: QAs que trabalham com projetos .NET
```

### 1.2 Escolha a Linguagem

Considere:
- **Python**: Rápido de desenvolver, ótimas bibliotecas
- **C#**: Integração com .NET, SpecFlow, NUnit
- **Java**: Maven/Gradle, TestNG, Cucumber
- **TypeScript**: Playwright, Jest, moderno

### 1.3 Defina Ferramentas Necessárias

Liste as ferramentas específicas além das básicas:

**Básicas (obrigatórias):**
- read_file, write_file, edit_file
- run_command
- list_directory, search_files

**Específicas (opcionais):**
- `run_selenium_test`
- `generate_page_object`
- `validate_api_schema`
- etc.

---

## Passo 2: Criar Estrutura

### 2.1 Criar Pasta do Agente

```bash
cd D:\ai-qa-agents\agents
mkdir meu-agente
cd meu-agente
```

### 2.2 Copiar Template Base

**Para C#:**
```bash
cp -r ../_ agents/_templates/csharp-template/* .
```

**Para Java:**
```bash
cp -r ../_templates/java-template/* .
# Organizar em estrutura Maven
mkdir -p src/main/java/com/qa/agents
mv *.java src/main/java/com/qa/agents/
```

**Para Python:**
```bash
# Use agents/python-qa como referência
cp -r ../python-qa/agent.py .
cp -r ../python-qa/tools.py .
cp -r ../python-qa/memory.py .
```

### 2.3 Criar Pastas Necessárias

```bash
mkdir memories      # Para armazenar memórias persistentes
mkdir tests         # Para testes unitários (opcional)
mkdir examples      # Para exemplos de uso (opcional)
```

---

## Passo 3: Implementar Agente

### 3.1 Estrutura Básica

O arquivo `Agent.*` deve ter:

```python
# Python exemplo
class Agent:
    def __init__(self, model, ollama_url, workspace_dir, max_iterations):
        self.model = model
        self.ollama_url = ollama_url
        self.workspace_dir = workspace_dir
        self.max_iterations = max_iterations
        self.tools = ToolExecutor(workspace_dir)
        self.memory = MemoryManager(agent_name=model)
        self.conversation_history = []

    def build_system_prompt(self):
        # Construir prompt com ferramentas e memórias
        pass

    def chat(self, user_message, verbose=True):
        # Loop principal de conversação
        pass

    def call_ollama(self):
        # Fazer requisição HTTP para Ollama
        pass

    def parse_tool_call(self, response):
        # Extrair JSON de tool call da resposta
        pass
```

### 3.2 Implementar `build_system_prompt()`

```python
def build_system_prompt(self):
    tools_desc = "\n".join([
        f"- {tool['name']}: {tool['description']}\n  Usage: {tool['usage']}"
        for tool in self.tools.get_available_tools()
    ])

    memory_context = self.memory.get_memories_as_context()

    return f"""You are an autonomous QA automation agent.
{memory_context}

AVAILABLE TOOLS:
{tools_desc}

HOW TO USE TOOLS:
Respond with JSON: {{"tool": "name", "arguments": {{}}, "reasoning": ""}}

RULES:
- Use tools by responding with JSON only
- When done, start response with "DONE:"
- Always explain your actions

Specialized in: {self.model}
Workspace: {self.workspace_dir}
"""
```

### 3.3 Implementar `call_ollama()`

```python
def call_ollama(self):
    messages = [
        {"role": "system", "content": self.build_system_prompt()}
    ] + self.conversation_history

    response = requests.post(
        f"{self.ollama_url}/api/chat",
        json={
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {"temperature": 0.7, "top_p": 0.9}
        },
        timeout=120
    )

    if response.status_code == 200:
        return response.json()['message']['content']
    else:
        return f"Error: {response.status_code}"
```

### 3.4 Implementar Loop de Conversação

```python
def chat(self, user_message, verbose=True):
    if user_message.startswith("#"):
        return self.handle_memory_command(user_message)

    self.conversation_history.append({"role": "user", "content": user_message})

    for iteration in range(self.max_iterations):
        response = self.call_ollama()

        # Parse tool call
        tool_call = self.parse_tool_call(response)

        if tool_call:
            # Execute tool
            result = self.tools.execute_tool(tool_call['tool'], **tool_call['arguments'])

            # Add to history
            self.conversation_history.append({"role": "assistant", "content": response})
            self.conversation_history.append({
                "role": "user",
                "content": f"Tool: {tool_call['tool']}\nResult: {json.dumps(result)}"
            })

        elif response.startswith("DONE:"):
            return response[5:].strip()
        else:
            self.conversation_history.append({"role": "assistant", "content": response})
            return response

    return "[WARNING] Max iterations reached"
```

---

## Passo 4: Implementar Ferramentas

### 4.1 Estrutura Básica de Tools

```python
class ToolExecutor:
    def __init__(self, workspace_dir):
        self.workspace_dir = Path(workspace_dir).resolve()
        self.command_history = []

    def get_available_tools(self):
        return [
            {"name": "read_file", "description": "...", "usage": "..."},
            {"name": "write_file", "description": "...", "usage": "..."},
            # ... outras ferramentas
        ]

    def execute_tool(self, tool_name, **kwargs):
        methods = {
            "read_file": self.read_file,
            "write_file": self.write_file,
            # ...
        }

        if tool_name in methods:
            return methods[tool_name](**kwargs)
        else:
            return {"success": False, "error": f"Unknown tool: {tool_name}"}
```

### 4.2 Implementar Ferramentas Básicas

#### read_file
```python
def read_file(self, file_path):
    try:
        full_path = (self.workspace_dir / file_path).resolve()

        # Security check
        if not str(full_path).startswith(str(self.workspace_dir)):
            return {"success": False, "error": "Access denied"}

        with open(full_path, 'r') as f:
            content = f.read()

        return {
            "success": True,
            "file_path": file_path,
            "content": content
        }
    except FileNotFoundError:
        return {"success": False, "error": f"File not found: {file_path}"}
```

#### write_file
```python
def write_file(self, file_path, content, create_dirs=True):
    try:
        full_path = (self.workspace_dir / file_path).resolve()

        if not str(full_path).startswith(str(self.workspace_dir)):
            return {"success": False, "error": "Access denied"}

        if create_dirs:
            full_path.parent.mkdir(parents=True, exist_ok=True)

        with open(full_path, 'w') as f:
            f.write(content)

        return {"success": True, "file_path": file_path}
    except Exception as e:
        return {"success": False, "error": str(e)}
```

#### edit_file
```python
def edit_file(self, file_path, old_text, new_text):
    result = self.read_file(file_path)
    if not result["success"]:
        return result

    content = result["content"]

    if old_text not in content:
        return {"success": False, "error": "Text not found in file"}

    new_content = content.replace(old_text, new_text, 1)
    return self.write_file(file_path, new_content, create_dirs=False)
```

#### run_command
```python
def run_command(self, command, timeout=30):
    try:
        self.command_history.append(command)

        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=self.workspace_dir
        )

        return {
            "success": result.returncode == 0,
            "command": command,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "return_code": result.returncode
        }
    except subprocess.TimeoutExpired:
        return {"success": False, "error": f"Timeout after {timeout}s"}
```

---

## Passo 5: Sistema de Memória

### 5.1 Copiar Implementação de Referência

```bash
# Para Python
cp ../python-qa/memory.py .
```

### 5.2 Principais Funcionalidades

```python
class MemoryManager:
    def add_memory(self, content, tags=None):
        # Adicionar memória persistente
        pass

    def list_memories(self, active_only=True):
        # Listar memórias
        pass

    def remove_memory(self, memory_id):
        # Remover memória
        pass

    def get_memories_as_context(self):
        # Retornar memórias formatadas para system prompt
        pass
```

### 5.3 Implementar Comandos de Memória no Agente

```python
def handle_memory_command(self, command):
    if command.startswith("#add memory "):
        content = command[12:].strip()
        result = self.memory.add_memory(content)
        self.system_prompt = self.build_system_prompt()  # Rebuild prompt
        return f"✓ {result['message']}"

    elif command == "#list memories":
        memories = self.memory.list_memories()
        # Format and return
        pass

    # ... outros comandos
```

---

## Passo 6: Docker

### 6.1 Criar Dockerfile

```dockerfile
# Exemplo Python
FROM python:3.11-slim

WORKDIR /app

# Copiar e instalar dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código
COPY . .

# Criar pasta de memórias
RUN mkdir -p memories

# Comando padrão
CMD ["python", "cli.py"]
```

### 6.2 Criar requirements.txt / package file

**Python:**
```txt
requests>=2.31.0
```

**C# (*.csproj):**
```xml
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net8.0</TargetFramework>
  </PropertyGroup>

  <ItemGroup>
    <PackageReference Include="System.Net.Http.Json" Version="8.0.0" />
    <PackageReference Include="Newtonsoft.Json" Version="13.0.3" />
  </ItemGroup>
</Project>
```

**Java (pom.xml):**
```xml
<dependencies>
    <dependency>
        <groupId>com.google.code.gson</groupId>
        <artifactId>gson</artifactId>
        <version>2.10.1</version>
    </dependency>
</dependencies>
```

### 6.3 Testar Build

```bash
docker build -t meu-agente .
docker run -it meu-agente
```

---

## Passo 7: Modelfile Ollama (Opcional)

Se você quiser criar um modelo especializado:

### 7.1 Criar Modelfile

```bash
cd ../../ollama-models
touch meu-agente.modelfile
```

### 7.2 Conteúdo do Modelfile

```
FROM codellama:13b

SYSTEM "Você é um especialista em [TECNOLOGIA]. Especializado em: [LISTA DE ESPECIALIDADES]. Sempre forneça código funcional e bem documentado."

PARAMETER temperature 0.2
PARAMETER top_p 0.9
```

### 7.3 Criar Modelo

```bash
docker exec ollama ollama create meu-agente -f /scripts/meu-agente.modelfile
```

### 7.4 Verificar

```bash
docker exec ollama ollama list
```

---

## Passo 8: Testes

### 8.1 Teste Manual

```bash
# Executar agente
cd agents/meu-agente
python cli.py

# Testar comandos básicos
> #add memory sempre usar tabs
> #list memories
> Create a simple test file
> Read the file you just created
```

### 8.2 Testes Automatizados (Opcional)

```python
# tests/test_agent.py
import pytest
from agent import Agent

def test_agent_initialization():
    agent = Agent()
    assert agent.model == "robot-expert"
    assert agent.max_iterations == 10

def test_memory_commands():
    agent = Agent()
    result = agent.chat("#add memory test")
    assert "Memory #1 added" in result
```

### 8.3 Checklist de Testes

- [ ] Agente inicializa corretamente
- [ ] Consegue chamar Ollama
- [ ] Ferramentas básicas funcionam
- [ ] Sistema de memória funciona
- [ ] Comandos de memória funcionam
- [ ] Loop de conversação funciona
- [ ] Detecta tool calls corretamente
- [ ] Segurança de workspace funciona

---

## Passo 9: Documentação

### 9.1 Criar README.md

Use o template em `agents/_templates/README-TEMPLATE.md`:

```bash
cp ../_ agents/_templates/README-TEMPLATE.md ./README.md
# Editar e preencher
```

### 9.2 Seções Obrigatórias

- Descrição
- Tecnologias
- Como usar
- Comandos disponíveis
- Exemplos de uso
- Troubleshooting

### 9.3 Adicionar ao README Principal

Editar `agents/README.md` e adicionar seu agente à lista.

---

## Exemplos Práticos

### Exemplo 1: Agente C# Selenium

```bash
# 1. Criar estrutura
mkdir agents/csharp-selenium
cd agents/csharp-selenium

# 2. Copiar template
cp -r ../_templates/csharp-template/* .

# 3. Criar arquivo de projeto
cat > CSharpSelenium.csproj << 'EOF'
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net8.0</TargetFramework>
  </PropertyGroup>
  <ItemGroup>
    <PackageReference Include="Selenium.WebDriver" Version="4.16.0" />
    <PackageReference Include="System.Net.Http.Json" Version="8.0.0" />
  </ItemGroup>
</Project>
EOF

# 4. Implementar ferramentas específicas em Tools.cs
# - run_selenium_test()
# - capture_screenshot()
# - get_element_locator()

# 5. Criar Dockerfile
cat > Dockerfile << 'EOF'
FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /app
COPY *.csproj .
RUN dotnet restore
COPY . .
RUN dotnet publish -c Release -o out

FROM mcr.microsoft.com/dotnet/runtime:8.0
WORKDIR /app
COPY --from=build /app/out .
ENTRYPOINT ["dotnet", "CSharpSelenium.dll"]
EOF

# 6. Build e teste
dotnet build
dotnet run

# 7. Criar README.md
# ... documentar ...
```

### Exemplo 2: Agente Java API Testing

```bash
# 1. Criar estrutura Maven
mkdir -p agents/java-api-testing/src/main/java/com/qa/agents
cd agents/java-api-testing

# 2. Criar pom.xml
cat > pom.xml << 'EOF'
<project>
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.qa.agents</groupId>
  <artifactId>java-api-testing</artifactId>
  <version>1.0</version>

  <dependencies>
    <dependency>
      <groupId>com.google.code.gson</groupId>
      <artifactId>gson</artifactId>
      <version>2.10.1</version>
    </dependency>
    <dependency>
      <groupId>io.rest-assured</groupId>
      <artifactId>rest-assured</artifactId>
      <version>5.4.0</version>
    </dependency>
  </dependencies>
</project>
EOF

# 3. Copiar templates Java
cp ../_templates/java-template/Agent.java src/main/java/com/qa/agents/

# 4. Implementar ferramentas específicas
# - validate_json_schema()
# - send_api_request()
# - compare_responses()

# 5. Build e teste
mvn clean package
java -jar target/java-api-testing-1.0.jar
```

---

## Dicas e Boas Práticas

### Segurança

1. **Sempre validar paths:**
   ```python
   full_path = (workspace_dir / file_path).resolve()
   if not str(full_path).startswith(str(workspace_dir)):
       raise SecurityError("Access denied")
   ```

2. **Sanitizar comandos:**
   ```python
   # Evitar command injection
   dangerous_chars = [';', '&&', '||', '`', '$']
   if any(char in command for char in dangerous_chars):
       return {"error": "Dangerous command detected"}
   ```

3. **Limitar tamanho de arquivos:**
   ```python
   MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
   if file_size > MAX_FILE_SIZE:
       return {"error": "File too large"}
   ```

### Performance

1. **Cache de modelos Ollama**
2. **Timeout adequado em requests**
3. **Limitar max_iterations**
4. **Lazy loading de dependências**

### Manutenibilidade

1. **Código bem documentado**
2. **Testes automatizados**
3. **Logging adequado**
4. **Versionamento semântico**

---

## Troubleshooting Comum

### Erro: "Cannot connect to Ollama"

**Solução:**
```bash
# Verificar se Ollama está rodando
docker ps | grep ollama

# Verificar porta
curl http://localhost:11434/api/tags
```

### Erro: "Tool not found"

**Solução:**
- Verificar se ferramenta está em `get_available_tools()`
- Verificar mapeamento em `execute_tool()`

### Erro: "Access denied: File outside workspace"

**Solução:**
- Usar paths relativos ao workspace
- Não usar `../` para sair do workspace

---

## Recursos Adicionais

- [Agentes Python de Referência](../agents/python-qa/)
- [Templates Base](../agents/_templates/)
- [Ollama API Documentation](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [README do Projeto](../README.md)

---

## Checklist Final

Antes de considerar seu agente completo:

- [ ] Código implementado e testado
- [ ] Sistema de memória funcionando
- [ ] Ferramentas básicas implementadas
- [ ] Dockerfile criado e testado
- [ ] README.md completo
- [ ] Exemplos de uso documentados
- [ ] Testes (manual ou automatizados)
- [ ] Segurança validada (workspace isolation)
- [ ] Adicionado ao `agents/README.md`
- [ ] Modelfile Ollama (se aplicável)

---

**Boa sorte com seu novo agente! 🚀**

Se tiver dúvidas, consulte a implementação de referência em `agents/python-qa/`.
