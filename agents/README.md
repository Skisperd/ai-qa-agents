# Agentes de Automação QA

Esta pasta contém todos os agentes de automação para diferentes linguagens e frameworks.

## Estrutura

```
agents/
├── python-qa/          # Agente autônomo em Python
├── csharp-automation/  # Agente de automação C# (em desenvolvimento)
├── java-selenium/      # Agente de automação Java + Selenium (em desenvolvimento)
└── _templates/         # Templates base para criar novos agentes
```

## Agentes Disponíveis

### Python QA Agent
**Pasta:** `python-qa/`
**Status:** ✅ Pronto para uso

Agente autônomo em Python com capacidades de:
- Ler, escrever e editar arquivos
- Executar comandos shell
- Buscar arquivos e código
- Gerenciar memórias persistentes (preferências do usuário)

**Como usar:**
```bash
cd agents/python-qa
python cli.py
```

**Modelos Ollama especializados:**
- `robot-expert` - Robot Framework
- `cypress-expert` - Cypress/E2E
- `api-expert` - API Testing
- `scenario-generator` - BDD/Gherkin
- `qa-reviewer` - Code Review
- `apidog-playwright-expert` - Apidog to Playwright

### C# Automation Agent
**Pasta:** `csharp-automation/`
**Status:** 🚧 Planejado

Agente de automação para testes em C#:
- Selenium WebDriver
- SpecFlow (BDD)
- NUnit/xUnit
- API Testing com RestSharp

### Java Selenium Agent
**Pasta:** `java-selenium/`
**Status:** 🚧 Planejado

Agente de automação para testes em Java:
- Selenium WebDriver
- Cucumber (BDD)
- TestNG/JUnit
- Rest Assured para APIs

## Como Adicionar um Novo Agente

Consulte: `docs/HOW-TO-ADD-NEW-AGENT.md` para instruções completas.

### Resumo Rápido:

1. **Criar pasta do agente:**
   ```bash
   mkdir agents/novo-agente
   ```

2. **Copiar template base:**
   ```bash
   cp -r agents/_templates/base/* agents/novo-agente/
   ```

3. **Implementar arquivos principais:**
   - `Agent.*` - Lógica principal do agente
   - `Tools.*` - Ferramentas e utilitários
   - `Memory.*` - Sistema de memória persistente
   - `Dockerfile` - Container Docker
   - `README.md` - Documentação

4. **Adicionar ao docker-compose.yml** (se necessário)

5. **Criar Modelfile do Ollama** (se usar LLM):
   ```bash
   # Em ollama-models/
   touch ollama-models/novo-agente.modelfile
   ```

## Sistema de Memória

Todos os agentes suportam memória persistente com comandos:

```bash
#add memory <instrução>       # Adicionar preferência
#list memories                # Listar memórias
#remove memory <id>           # Remover memória
#clear memories               # Limpar todas
```

Exemplos de memórias úteis:
- `#add memory nunca usar emojis`
- `#add memory sempre usar tabs ao invés de espaços`
- `#add memory preferir programação funcional`
- `#add memory escrever testes em pytest`

## Tecnologias Comuns

Todos os agentes compartilham:
- **Sistema de Memória Persistente** - Preferências do usuário
- **Ferramentas de Manipulação de Arquivos** - Read, Write, Edit
- **Execução de Comandos Shell** - Para automação
- **Integração com Ollama** - Para LLMs locais
- **Docker Support** - Para isolamento e portabilidade

## Próximos Passos

1. ✅ Agente Python completo com sistema de memória
2. 🚧 Criar templates base (`_templates/`)
3. 🚧 Implementar agente C#
4. 🚧 Implementar agente Java
5. 📝 Documentação completa para cada agente
