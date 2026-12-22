
# Fundamentos de Segurança da Informação

## Vulnerabilidade

Fraqueza em software, hardware, configuração ou processo que pode ser explorada e comprometer a segurança.

Exemplo: uma aplicação que constrói consultas SQL concatenando entradas do usuário.

## Ameaça

Evento, agente ou circunstância capaz de causar danos a um ativo.

Exemplo: uma tentativa não autorizada de acessar informações de uma aplicação.

## Risco

Combinação da possibilidade de um evento ocorrer e das consequências que ele pode causar.

O risco deve considerar contexto, exposição, controles existentes e impacto.

## Tríade CIA

### Confidencialidade

Garantir que informações sejam acessadas somente por pessoas autorizadas.

### Integridade

Garantir que informações não sejam modificadas indevidamente.

### Disponibilidade

Garantir que sistemas e informações estejam acessíveis quando necessários.

## Impacto

Avalia as consequências de uma vulnerabilidade para pessoas, processos, sistemas e negócios.

Classificação sugerida:

- Baixo
- Médio
- Alto
- Crítico

## Probabilidade

Avalia a possibilidade de exploração considerando exposição, facilidade, pré-condições e controles existentes.

Classificação sugerida:

- Baixa
- Média
- Alta
- Muito alta

## Severidade

Representa a gravidade do problema considerando impacto, probabilidade e contexto.

Não deve ser definida arbitrariamente. Quando houver dados suficientes, pode-se utilizar CVSS como referência complementar.

## Boas práticas

1. Utilizar consultas SQL parametrizadas.
2. Validar entradas de dados.
3. Aplicar o princípio do menor privilégio.
4. Proteger credenciais e segredos.
5. Manter dependências atualizadas.
6. Implementar autenticação e autorização adequadas.
7. Registrar eventos relevantes.
8. Realizar backups e testar restaurações.
9. Utilizar HTTPS.
10. Realizar revisões de segurança periódicas.

## Referências

- OWASP Top 10: https://owasp.org/www-project-top-ten/
- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/
- CWE: https://cwe.mitre.org/
- CVE: https://www.cve.org/
- CVSS: https://www.first.org/cvss/
- MITRE ATT&CK: https://attack.mitre.org/
* `agent/knowledge/security-basics.md`: fundamentos de segurança da informação, vulnerabilidades, ameaças, riscos, tríade CIA e boas práticas.