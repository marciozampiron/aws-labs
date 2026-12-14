# AWS Labs

Laboratórios práticos na AWS para testar conceitos. **Cada lab é um repositório próprio**, criado a partir
do mesmo template e no mesmo formato. Este repositório é o índice da série.

Cada lab parte de uma pergunta, monta a menor arquitetura que responde a ela, registra o que aconteceu
e fecha com o custo estimado, o custo real e o teardown.

Padrões que valem para todos os labs:

- **Agentes com [Strands Agents](https://strandsagents.com)** (Python), modelo via Amazon Bedrock, **rodando no Amazon Bedrock AgentCore Runtime**.
- **Servidores MCP da AWS** para desenvolver (documentação, preços, custos) e como ferramentas dos agentes.
- **Infra como código** (CloudFormation por padrão), tudo com as tags `project=aws-labs` e `lab=<id>`.
- **Quatro diagramas por lab**: arquitetura com ícones oficiais da AWS, sequência, estados e fluxograma.
- **Cinco casos de uso reais** por lab, para mostrar onde a arquitetura resolve um problema de verdade.
- **Custo no fim de cada lab**: estimativa antes, valor real depois, teardown sempre.
- **Documentação autocontida**: cada repositório pode ser lido sozinho e virar um artigo.

## Índice de labs

| # | Lab | Conceito testado | Serviços | Status | Custo real |
|---|---|---|---|---|---|
| 01 | [Agente Strands com AgentCore Browser](https://github.com/marciozampiron/aws-lab-01-agentcore-browser-crawler) | Agente no AgentCore Runtime navegando com o AgentCore Browser; crawler também como MCP | AgentCore Browser, AgentCore Runtime, Bedrock (Nova 2 Lite), S3, Cognito, ECR | em-andamento | Pendente (estimativa de uso: ~US$ 0,12 em 2026-12-14) |

Status possíveis: `planejado`, `em-andamento`, `concluido`, `arquivado`.

## Como a série está organizada

| Repositório | Papel |
|---|---|
| [`aws-labs`](https://github.com/marciozampiron/aws-labs) | Este índice: link, status e custo de cada lab |
| [`aws-labs-template`](https://github.com/marciozampiron/aws-labs-template) | Template de lab (Use this template), com convenções, guias e ferramentas |
| `aws-lab-NN-slug` | Um repositório por lab, criado a partir do template |

Todo repositório de lab roda o `tools/check_lab.py` no GitHub Actions a cada push. Ele confere a estrutura,
os quatro diagramas, os cinco casos de uso, a seção de custo e procura dados sensíveis (número de conta,
ARNs, chaves, e-mails, caminhos locais).

## Começar um lab novo

1. No [`aws-labs-template`](https://github.com/marciozampiron/aws-labs-template), clique em **Use this template** e crie `aws-lab-NN-slug`.
2. Rode `./tools/init_lab.sh NN slug "Título"` no repositório novo.
3. Adicione a linha do lab no índice acima.

## Para o projeto de artigos

Cada lab traz em `docs/guide/article-guide.md` onde está cada informação (brief, casos de uso, arquitetura,
passos, resultados, custo). Leia o README do lab e siga os links dele.
