# Quick Start - Segunda-feira

> **Guia rápido para começar a criar seus agentes na segunda-feira**

---

## 1️⃣ Teste o Sistema de Memória (5 min)

```bash
cd D:\ai-qa-agents\qa-agent
python cli.py
```

**No prompt do agente:**
```bash
> #add memory nunca usar emojis
✓ Memory #1 added

> #add memory sempre usar Page Object Model
✓ Memory #2 added

> #list memories
[mostra suas memórias]

> Create a login test
[o agente vai seguir suas memórias!]

> /exit
```

---

## 2️⃣ Criar Agente C# (2-3 horas)

### Passo 1: Copiar Template
```bash
cd D:\ai-qa-agents\agents
cp -r _templates/csharp-template csharp-selenium
cd csharp-selenium
```

### Passo 2: Criar Projeto .NET
```bash
cat > CSharpSelenium.csproj << 'EOF'
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net8.0</TargetFramework>
  </PropertyGroup>
  <ItemGroup>
    <PackageReference Include="Selenium.WebDriver" Version="4.16.0" />
    <PackageReference Include="Newtonsoft.Json" Version="13.0.3" />
    <PackageReference Include="System.Net.Http.Json" Version="8.0.0" />
  </ItemGroup>
</Project>
EOF
```

### Passo 3: Implementar MemoryManager.cs
```bash
# Copiar estrutura da versão Python
# Adaptar para C# (usar JSON.NET)
```

### Passo 4: Testar
```bash
dotnet build
dotnet run
```

### Passo 5: Criar README.md
```bash
cp ../_templates/README-TEMPLATE.md README.md
# Editar e preencher
```

**Guia completo:** `docs/HOW-TO-ADD-NEW-AGENT.md` (seção C#)

---

## 3️⃣ Criar Agente Java + Selenium (2-3 horas)

### Passo 1: Criar Estrutura Maven
```bash
cd D:\ai-qa-agents\agents
mkdir -p java-selenium/src/main/java/com/qa/agents
cd java-selenium
```

### Passo 2: Copiar Template
```bash
cp ../_templates/java-template/Agent.java src/main/java/com/qa/agents/
```

### Passo 3: Criar pom.xml
```bash
cat > pom.xml << 'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.qa.agents</groupId>
  <artifactId>java-selenium</artifactId>
  <version>1.0.0</version>

  <dependencies>
    <dependency>
      <groupId>org.seleniumhq.selenium</groupId>
      <artifactId>selenium-java</artifactId>
      <version>4.16.0</version>
    </dependency>
    <dependency>
      <groupId>com.google.code.gson</groupId>
      <artifactId>gson</artifactId>
      <version>2.10.1</version>
    </dependency>
  </dependencies>

  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.11.0</version>
        <configuration>
          <source>17</source>
          <target>17</target>
        </configuration>
      </plugin>
    </plugins>
  </build>
</project>
EOF
```

### Passo 4: Implementar Classes
```bash
# Criar:
# - src/main/java/com/qa/agents/ToolExecutor.java
# - src/main/java/com/qa/agents/MemoryManager.java
# - src/main/java/com/qa/agents/CLI.java
```

### Passo 5: Build e Teste
```bash
mvn clean package
java -cp target/java-selenium-1.0.0.jar com.qa.agents.CLI
```

### Passo 6: Criar README.md
```bash
cp ../_templates/README-TEMPLATE.md README.md
# Editar e preencher
```

**Guia completo:** `docs/HOW-TO-ADD-NEW-AGENT.md` (seção Java)

---

## 📚 Documentação

### Leitura Essencial:
1. **`docs/HOW-TO-ADD-NEW-AGENT.md`** ← PRINCIPAL (800+ linhas)
2. `agents/_templates/README.md` ← Como usar templates
3. `agents/README.md` ← Visão geral

### Código de Referência:
- **Python completo:** `agents/python-qa/`
- **Template C#:** `agents/_templates/csharp-template/`
- **Template Java:** `agents/_templates/java-template/`

### Detalhes Técnicos:
- `CHANGELOG-REFACTORING.md` ← Tudo que foi feito
- `RESUMO-MELHORIAS.md` ← Resumo executivo

---

## 🛠️ Ferramentas Necessárias

### Para C#:
```bash
# .NET SDK 8.0
dotnet --version

# Se não tiver:
# Baixar: https://dotnet.microsoft.com/download
```

### Para Java:
```bash
# Maven
mvn --version

# Se não tiver:
# Baixar: https://maven.apache.org/download.cgi
```

### Para ambos:
```bash
# Docker (para testes)
docker --version

# Ollama rodando
docker ps | grep ollama
```

---

## 🎯 Checklist Segunda-feira

### Manhã (preparação):
- [ ] Ler `docs/HOW-TO-ADD-NEW-AGENT.md`
- [ ] Testar memória (`cd qa-agent && python cli.py`)
- [ ] Explorar templates

### Tarde (desenvolvimento):
- [ ] Criar agente C# **OU** Java
- [ ] Implementar ferramentas básicas
- [ ] Testar localmente
- [ ] Documentar

### Opcional:
- [ ] Criar segundo agente
- [ ] Adicionar ao docker-compose.yml
- [ ] Criar Modelfile customizado

---

## 💡 Dicas

### 1. Comece simples
- ✅ Copie template
- ✅ Faça build funcionar primeiro
- ✅ Adicione ferramentas aos poucos

### 2. Use o Python como referência
- `agents/python-qa/` tem tudo implementado
- Copie a lógica e adapte para C#/Java

### 3. Teste frequentemente
- Build a cada mudança
- Teste ferramentas individuais
- Use prints/logs para debug

### 4. Documente enquanto faz
- Anote comandos que funcionaram
- Liste problemas encontrados
- Atualize README.md

---

## 🆘 Troubleshooting

### Build falha
```bash
# C#
dotnet clean
dotnet restore
dotnet build

# Java
mvn clean
mvn compile
```

### Ollama não conecta
```bash
# Verificar se está rodando
docker ps | grep ollama

# Verificar porta
curl http://localhost:11434/api/tags
```

### Template não copia
```bash
# Usar caminho absoluto
cp -r "D:\ai-qa-agents\agents\_templates\csharp-template" "D:\ai-qa-agents\agents\meu-agente"
```

---

## 📞 Precisa de Ajuda?

1. **Leia primeiro:** `docs/HOW-TO-ADD-NEW-AGENT.md`
2. **Veja exemplo:** `agents/python-qa/`
3. **Consulte templates:** `agents/_templates/`

---

## 🎊 Boa Sorte!

**Tudo está pronto para você criar seus agentes na segunda-feira!**

**Estrutura organizada ✅**
**Templates prontos ✅**
**Documentação completa ✅**
**Sistema de memória funcionando ✅**

**Agora é só seguir o guia e desenvolver! 🚀**

---

**Tempo estimado por agente:** 2-4 horas
**Dificuldade:** Média (com guias, fica fácil!)

**Bom desenvolvimento! 💪**
