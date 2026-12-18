# Simulação Educacional de Malware em Python (DIO + Santander)

Projeto prático de Segurança da Informação desenvolvido em **ambiente 100% isolado** (`C:\lab_malware_sim\`, Windows 11 + VS Code + `.venv`) para compreender o funcionamento, a recuperação e os controles defensivos associados a ameaças simuladas.

> **Aviso ético:** código exclusivamente educacional, executado apenas sobre arquivos fictícios em laboratório controlado.

## Estrutura do Repositório

```text
├── README.md
├── .gitignore
├── requirements.txt
├── ransomware/
│   ├── gerar_chave.py
│   ├── ransomware_sim.py
│   └── descriptografar_sim.py
├── keylogger/
│   └── keylogger_sim.py
├── defesa/
│   └── medidas_mitigacao.md
└── images/
    ├── 01_gerar_chave.png
    ├── 02_execucao_cifragem.png
    ├── 03_descriptografando.png
    ├── 01_execucao_keylogger.png
    └── 02_log_captura.png
