# Contribuindo com o VozCode

Obrigado pelo interesse! Este projeto é pequeno e aberto a ideias.

## Antes de abrir uma issue

- Rode `vozcode doctor` e cole a saída.
- Inclua as últimas linhas de `%LOCALAPPDATA%\vozcode\vozcode.log`.
- Diga a versão (`vozcode --version`), o Windows e o modelo usado.

## Ambiente de desenvolvimento

```powershell
git clone https://github.com/pedroFurlaniQA/vozcode.git
cd vozcode
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
```

Para testar o atalho sem esperar o modelo baixar, use `vozcode file <audio.wav> --stdout`.

## Padrões do código

- Python 3.10+, tipagem nas funções públicas, `ruff` limpo (`ruff check src tests`).
- Nada de rede em tempo de execução além do download do modelo.
- Áudio nunca é gravado em disco nem enviado para servidores.
- Mudanças de comportamento precisam de teste em `tests/` e entrada no `CHANGELOG.md`.
- Comentários e docstrings em inglês; README e mensagens de usuário em português (há versão em inglês).

## Pull requests

1. Abra uma issue descrevendo o problema ou a ideia.
2. Faça um fork, crie um branch (`feat/minha-feature`) e commits pequenos.
3. Garanta que `pytest` e `ruff` passam.
4. Descreva no PR o que mudou e como testar.

Ao contribuir, você concorda que sua contribuição é licenciada sob a MIT.
