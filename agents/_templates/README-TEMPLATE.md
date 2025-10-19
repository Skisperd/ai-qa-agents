# [NOME DO AGENTE]

> Template para criar novos agentes de automação QA

## Descrição

[Descreva o propósito deste agente]

## Tecnologias

- [Framework principal]
- [Linguagem]
- [Bibliotecas importantes]

## Estrutura de Arquivos

```
[nome-agente]/
├── Agent.*           # Lógica principal do agente
├── Tools.*           # Ferramentas e utilitários
├── Memory.*          # Sistema de memória persistente
├── Dockerfile        # Container Docker
├── [package.json|requirements.txt|*.csproj|pom.xml]
└── README.md         # Esta documentação
```

## Como Usar

### Pré-requisitos

- [Listar pré-requisitos]

### Instalação

```bash
# Instalar dependências
[comandos de instalação]
```

### Execução

```bash
# Modo interativo
[comando para executar]

# Modo single-shot
[comando com parâmetros]
```

## Comandos Disponíveis

### Comandos de Sistema
- `/help` - Mostrar ajuda
- `/status` - Ver status do agente
- `/exit` - Sair

### Comandos de Memória
- `#add memory <texto>` - Adicionar preferência persistente
- `#list memories` - Listar memórias
- `#remove memory <id>` - Remover memória
- `#clear memories` - Limpar todas as memórias

## Exemplos de Uso

### Exemplo 1: [Título]
```bash
> [comando ou input do usuário]
```

### Exemplo 2: [Título]
```bash
> [comando ou input do usuário]
```

## Arquitetura

[Explicar como o agente funciona internamente]

### Fluxo de Execução

1. Usuário envia mensagem
2. Agente processa com LLM
3. Executa ferramentas necessárias
4. Retorna resultado

### Ferramentas Disponíveis

- `read_file` - Ler arquivos
- `write_file` - Escrever arquivos
- `edit_file` - Editar arquivos
- `run_command` - Executar comandos
- `list_directory` - Listar diretórios
- `search_files` - Buscar em arquivos

## Configuração

### Variáveis de Ambiente

```bash
OLLAMA_URL=http://localhost:11434
MODEL_NAME=[nome-do-modelo]
WORKSPACE_DIR=.
MAX_ITERATIONS=10
```

## Sistema de Memória

Este agente suporta memórias persistentes. Exemplos:

```bash
#add memory nunca usar emojis
#add memory sempre adicionar tratamento de erros
#add memory preferir async/await
```

## Troubleshooting

### Erro: [Problema comum]
**Solução:** [Como resolver]

### Erro: [Outro problema]
**Solução:** [Como resolver]

## Desenvolvimento

### Adicionar Nova Ferramenta

1. Criar método em `Tools.*`
2. Adicionar à lista de ferramentas
3. Documentar no README

### Testes

```bash
# Executar testes
[comando de teste]
```

## Contribuindo

[Instruções para contribuir]

## Licença

[Informação de licença]
