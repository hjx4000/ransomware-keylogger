# Medidas de Prevenção, Detecção e Defesa

Documento de reflexão defensiva associado ao projeto prático de simulação educacional em Python (DIO + Santander), executado em ambiente isolado no Windows 11 (`C:\lab_malware_sim\`).

## 1. Defesa contra Ransomware Simulado

- **Prevenção**
  - Backups offline e imutáveis (regra 3-2-1), testados periodicamente para restauração.
  - Princípio do menor privilégio e bloqueio de execução não autorizada (controle de aplicação / AppLocker / WDAC).
  - Proteção de pastas críticas e redução de superfície de ataque (atualizações de sistema e software).
- **Detecção**
  - Monitoramento de alterações em massa de arquivos, renomeações em lote e aumento de entropia.
  - Telemetria de EDR/antivírus (incluindo Windows Defender) e correlação de eventos em SIEM.
- **Resposta e Recuperação**
  - Isolamento imediato do host da rede, contenção de processos e revogação de credenciais/sessões.
  - Restauração a partir de cópia íntegra e investigação da causa raiz.

## 2. Defesa contra Keylogger Simulado

- **Prevenção**
  - Hardening de endpoint e restrição de hooks globais de teclado para binários/scripts não confiáveis.
  - Autenticação multifator resistente a phishing (FIDO2/WebAuthn) e uso de gerenciadores de senha.
  - Isolamento de sessões sensíveis e revisão de execução em segundo plano (`.pyw` / `pythonw.exe`).
- **Detecção**
  - Auditoria de processos ativos, tarefas agendadas e serviços fora do padrão.
  - Regras de firewall/egress para detectar conexões SMTP (ex.: porta 587/TLS) ou exfiltração anômala a partir de hosts comuns.
- **Resposta**
  - Remoção do artefato, rotação imediata de credenciais expostas e análise forense do log local (`log_teclas.txt`).

## 3. Controles Transversais (Rede, Sandboxing e Pessoas)

- **Firewall e Segmentação:** limitar tráfego de saída, bloquear destinos suspeitos e segmentar laboratórios/VMs da rede principal.
- **Sandboxing e Isolamento:** validar anexos, executáveis e scripts em VMs descartáveis ou ambientes controlados antes de qualquer uso operacional.
- **Conscientização do Usuário:** treinamento contínuo contra phishing, engenharia social, anexos maliciosos e execução de scripts de origem duvidosa.
- **Gestão de Segredos no Desenvolvimento:** nunca versionar chaves (`chave.key`), logs de captura (`log_teclas.txt`) ou credenciais em repositórios Git; usar `.gitignore` e variáveis de ambiente.
