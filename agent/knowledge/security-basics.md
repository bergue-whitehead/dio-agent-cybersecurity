
# Fundamentos de Segurança da Informação

## 1. Vulnerabilidade

É uma fraqueza em software, hardware, configuração ou processo que pode comprometer a segurança de um sistema.

Exemplo: uma aplicação que utiliza concatenação de entradas do usuário em consultas SQL.

## 2. Ameaça

É uma circunstância ou agente capaz de explorar uma vulnerabilidade e causar danos.

Exemplo: uma tentativa de acesso não autorizado a informações.

## 3. Risco

É a combinação entre a probabilidade de um evento ocorrer e o impacto que ele pode causar.

A avaliação deve considerar o contexto, a exposição e os controles existentes.

## 4. Tríade CIA

### Confidencialidade
Garante que informações sejam acessadas somente por pessoas autorizadas.

### Integridade
Garante que informações não sejam modificadas indevidamente.

### Disponibilidade
Garante que sistemas e informações estejam acessíveis quando necessários.

## 5. Impacto

Avalia as consequências de uma vulnerabilidade.

Classificações:
- Baixo
- Médio
- Alto
- Crítico

## 6. Probabilidade

Avalia a possibilidade de exploração considerando exposição, facilidade e controles existentes.

Classificações:
- Baixa
- Média
- Alta
- Muito alta

## 7. Severidade

Representa a gravidade de uma vulnerabilidade considerando impacto, probabilidade e contexto.

A classificação deve ser justificada e pode utilizar o CVSS como referência complementar.

## 8. Boas práticas

1. Utilizar consultas SQL parametrizadas.
2. Validar entradas de dados.
3. Aplicar o princípio do menor privilégio.
4. Proteger credenciais e segredos.
5. Manter dependências atualizadas.
6. Utilizar HTTPS.
7. Implementar autenticação segura.
8. Realizar backups periódicos.
9. Registrar eventos relevantes.
10. Realizar revisões de segurança.

## 9. Referências

- OWASP: https://owasp.org/
- CWE: https://cwe.mitre.org/
- CVE: https://www.cve.org/
- CVSS: https://www.first.org/cvss/
- MITRE ATT&CK: https://attack.mitre.org/
