
# DIO Agent Cybersecurity

> Especialização do DIO Agent para análise de vulnerabilidades e aprendizado em cibersegurança.

## Sobre o projeto

Este projeto apresenta uma evolução do DIO Agent, agente educacional desenvolvido pela Digital Innovation One.

O objetivo é especializar o agente para atuar como mentor de cibersegurança, conduzindo análises de vulnerabilidades de maneira estruturada, didática e responsável.

A especialização utiliza arquivos Markdown para definir conhecimentos, personalidade e procedimentos. Não existe treinamento ou ajuste dos pesos de um modelo de IA.

## Objetivos

- Identificar vulnerabilidades em aplicações.
- Compreender ameaças e riscos.
- Avaliar impacto e probabilidade.
- Classificar severidade.
- Recomendar medidas corretivas.
- Validar correções.
- Desenvolver o raciocínio de segurança.

## Tecnologias e conceitos

- Python
- SQL
- SQLite
- AppSec
- OWASP
- CWE
- CVSS
- MITRE ATT&CK
- Engenharia de contexto para agentes de IA

## Arquivos adicionados e modificados

| Arquivo | Finalidade |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Procedimento de análise |
| `skills/vulnerability-analysis/README.md` | Documentação da skill |
| `agent/knowledge/security-basics.md` | Base de conhecimento |
| `agent/persona.md` | Especialização da personalidade |
| `AGENTS.md` | Registro da nova skill |
| `lab/app_vulnerable.py` | Exemplo vulnerável |
| `lab/app_secure.py` | Exemplo corrigido |

## Como executar

### 1. Clonar o projeto

```bash
git clone https://github.com/SEU-USUARIO/dio-agent-cybersecurity.git
cd dio-agent-cybersecurity
```

### 2. Instalar o harness

Instale o Hermes conforme sua documentação oficial:

https://hermes-agent.nousresearch.com/docs

### 3. Abrir o projeto

Abra um terminal dentro da pasta do projeto.

Inicie o Hermes nesse diretório para que ele consiga ler o AGENTS.md e os arquivos da especialização.

### 4. Testar o laboratório

Requer Python 3.

```bash
python lab/app_vulnerable.py
```

Para testar a versão corrigida:

```bash
python lab/app_secure.py
```

Os exemplos utilizam SQLite em memória e não precisam de servidores externos.

## Exemplos de prompts

### Análise de código

"Analise meu app.py como especialista em AppSec. Identifique vulnerabilidades, explique os riscos e recomende correções."

### Avaliação de risco

"Explique o impacto, a probabilidade e a severidade desta vulnerabilidade."

### Análise de infraestrutura

"Quero avaliar a segurança de um servidor Ubuntu de laboratório. Primeiro, faça perguntas para entender o ambiente e o escopo autorizado."

### Validação

"Revise a versão corrigida da aplicação e verifique se a vulnerabilidade original foi mitigada."

## Melhoria escolhida

Foi implementado um modelo padronizado de relatório de segurança, contendo:

- Ativo analisado.
- Vulnerabilidade.
- Evidências.
- Impacto.
- Probabilidade.
- Severidade.
- Riscos à confidencialidade, integridade e disponibilidade.
- Correção recomendada.
- Validação da mitigação.

Essa padronização facilita a comparação entre análises e aproxima o processo de práticas profissionais de AppSec.

## Segurança e ética

Os exemplos são exclusivamente educacionais.

Qualquer análise de aplicações ou infraestrutura deve ocorrer em ambientes próprios ou com autorização explícita.

Não utilize o projeto para realizar testes contra sistemas de terceiros.

## Evidências

Adicione nesta seção capturas de tela de:

1. Análise do código vulnerável.
2. Identificação do SQL Injection.
3. Correção com consulta parametrizada.
4. Nova análise após a correção.
5. Perguntas de contexto feitas pelo agente.

## Projeto original

https://github.com/digitalinnovationone/dio-agent

## Autor

Projeto desenvolvido como desafio educacional da DIO.

Desenvolvido para estudos de Inteligência Artificial aplicada à cibersegurança.
