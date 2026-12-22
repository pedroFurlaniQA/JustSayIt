<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/docs/assets/logo-dark.svg">
    <img alt="JustSayIt: local voice dictation. Speak, pause, paste." src="https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/docs/assets/logo-light.svg" width="760">
  </picture>
</p>

<!-- languages:start -->
<p align="center">
  <a href="README.md">English</a> |
  <b>Português</b> |
  <a href="README.es.md">Español</a> |
  <a href="README.fr.md">Français</a> |
  <a href="README.de.md">Deutsch</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.ja.md">日本語</a> |
  <a href="README.ko.md">한국어</a>
</p>
<!-- languages:end -->

<p align="center">
  <a href="https://github.com/pedroFurlaniQA/JustSayIt/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/pedroFurlaniQA/JustSayIt?style=flat&logo=github&label=stars"></a>
  <a href="https://pypi.org/project/justsayit/"><img alt="PyPI" src="https://img.shields.io/pypi/v/justsayit?logo=pypi&logoColor=white&label=pypi"></a>
  <a href="https://pepy.tech/projects/justsayit"><img alt="Downloads" src="https://img.shields.io/pepy/dt/justsayit?label=downloads"></a>
  <a href="https://github.com/pedroFurlaniQA/JustSayIt/actions/workflows/ci.yml"><img alt="Test suite" src="https://img.shields.io/github/actions/workflow/status/pedroFurlaniQA/JustSayIt/ci.yml?branch=main&logo=githubactions&logoColor=white&label=test%20suite"></a>
  <a href="https://pypi.org/project/justsayit/"><img alt="Python versions" src="https://img.shields.io/pypi/pyversions/justsayit?logo=python&logoColor=white"></a>
  <a href="https://github.com/pedroFurlaniQA/JustSayIt/releases"><img alt="Platform: Windows" src="https://img.shields.io/badge/platform-Windows-0078D6?logo=windows&logoColor=white"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/github/license/pedroFurlaniQA/JustSayIt?label=license"></a>
  <a href="https://github.com/astral-sh/ruff"><img alt="Ruff" src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json"></a>
</p>

<p align="center">
  <a href="#novidades">Novidades</a> ·
  <a href="#o-que-faz">O que faz</a> ·
  <a href="#para-quem-é">Para quem é</a> ·
  <a href="#início-rápido">Início rápido</a> ·
  <a href="#instalação">Instalação</a> ·
  <a href="#setup-e-idiomas">Idiomas</a> ·
  <a href="#uso">Uso</a> ·
  <a href="#configuração">Configuração</a> ·
  <a href="#como-funciona">Como funciona</a> ·
  <a href="#solução-de-problemas">Solução de problemas</a> ·
  <a href="#roadmap">Roadmap</a>
</p>

> Esta é uma tradução do [README em inglês](README.md). Se houver diferenças entre as versões, a versão em inglês prevalece.

---

> **just say it** /dʒʌst seɪ ɪt/ *(inglês: "é só dizer")*: deixe o teclado de lado — aperte um atalho, diga o que quer, faça uma pausa, e o texto está onde você estava digitando.

**Quer parar de digitar — no chat, no e-mail, nas anotações, nos documentos, no terminal ou em qualquer campo do navegador — sem que sua voz saia do seu PC?**

O `JustSayIt` é uma ferramenta de ditado por voz local para Windows. Ele grava enquanto você fala, para sozinho quando você faz uma pausa, transcreve com Whisper no seu próprio computador e cola o texto no campo em foco — pronto para revisar e enviar. Ele responde a três perguntas:

| Pergunta | Resposta |
|---|---|
| **O que faz** | Ouve pelo microfone, detecta o fim da fala (VAD), transcreve localmente com Whisper e cola o texto com `Ctrl+V` (ou envia por um comando CLI). O áudio nunca sai da sua máquina. |
| **Para que serve** | Ditar mensagens, e-mails, anotações, documentos, prompts e mensagens de commit em qualquer app com campo de texto — fale em vez de digitar. |
| **Como usar** | Instale com `install.ps1`, com o `.exe` das Releases ou com `pipx install justsayit`; rode `justsayit setup` uma vez; depois aperte `Ctrl+Alt+D`, fale e faça uma pausa. Opcional: `justsayit widget` adiciona um botão flutuante que grava e abre uma caixa de vidro para revisar o texto antes de copiar ou colar. |

## Novidades

- **0.5.0** — o widget flutuante agora roda em **Qt (PySide6)** com uma superfície **liquid glass** de verdade: captura o desktop atrás dele, aplica desfoque e refração, e a forma de onda e o brilho acompanham os níveis reais do microfone e o cursor. Ajuste o visual no novo bloco `glass` do `config.json`; a caixa de revisão também ganhou polimento visual.
- **0.4.5** — o widget agora abre uma **caixa de revisão em vidro líquido** com a transcrição para você editar antes de **Copiar** ou **Colar**. Com o widget desligado, o ditado continua colando automaticamente como antes. O projeto agora é totalmente genérico: fale em vez de digitar, em qualquer app.
- **0.4.4** — digite o comando em minúsculas: `justsayit setup`, `justsayit run`, `justsayit widget`. A forma com maiúsculas `JustSayIt` continua funcionando.
- **0.4.3** — o `justsayit setup` agora pergunta o **atalho para começar a gravar** com uma lista de opções (`Ctrl+Alt+D` padrão, `Ctrl+Alt+Space`, `Ctrl+Alt+J`, `Ctrl+Alt+K`, `Ctrl+Alt+U`, `Ctrl+Alt+X`) e mostra o atalho ao terminar. Também dá para passar `--hotkey "ctrl+alt+space"`.
- **0.4.2** — o setup sempre começa em inglês até você escolher o idioma da interface.

Veja o [CHANGELOG.md](CHANGELOG.md) para todas as versões.

## O que faz

Aperte um atalho (ou clique no widget flutuante), fale, e o texto aparece onde você estava digitando. Um **detector de atividade de voz (VAD)** encerra a gravação quando você faz uma pausa e o **Whisper** transcreve localmente (o áudio nunca sai da sua máquina). Com o widget desligado, o texto é colado no campo em foco com `Ctrl+V` — pronto para revisar e enviar; com o widget ligado, abre uma caixa de revisão em vidro para você editar antes.

`Ctrl+Alt+D` → fale → pause → texto no campo em foco — ou clique no widget 🎙 flutuante, que grava e depois mostra a transcrição numa caixa editável de vidro líquido.

- 🔒 **100% local** — o áudio nunca sai do seu computador. Só o modelo é baixado uma vez.
- ⚡ **Sem botão de parar** — o VAD encerra a gravação no silêncio.
- 🎙 **Widget flutuante com pré-visualização editável** — clique para gravar; ao terminar, uma caixa de vidro líquido deixa você corrigir o texto e então **Copiar** ou **Colar** na janela que estava ativa antes do clique.
- 🌍 **Interface traduzida** — inglês por padrão, com Português (Brasil), Español, Français e Deutsch; o setup escolhe o modelo Whisper certo para o seu idioma.
- 🧠 **Dica de vocabulário** — `initial_prompt` ajuda o Whisper com nomes e termos que você usa sempre (o padrão é uma frase neutra do dia a dia).
- ⌨️ **Modo CLI opcional** — envie a transcrição para qualquer comando com `run_command` e `run_cwd`.

## Para quem é

- **Quem prefere falar a digitar** — chat, e-mail, anotações, documentos, buscas e formulários: o JustSayIt funciona no nível do sistema operacional, então funciona em qualquer app com campo de texto (navegador, chat, pacote de escritório, editor, terminal).
- **Desenvolvedores que vivem no terminal** — dite mensagens de commit, descrições de PR, relatos de issue e prompts sem tirar a mão do teclado.
- **Times de suporte, vendas e escritório** — responda clientes e escreva relatórios falando, com uma etapa de revisão antes de enviar.
- **Quem sofre com esforço no pulso ou LER** — menos teclas e menos digitação.
- **Quem se preocupa com privacidade** — sem conta, sem chave de API, sem nuvem: o modelo roda no seu PC e o áudio nunca é enviado.

## Início rápido

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1   # instala, roda o justsayit setup, adiciona o comando ao PATH e ativa o autostart
```

1. Responda às quatro perguntas do setup: **idioma da interface**, **idioma do ditado**, **atalho** e **qualidade do modelo**.
2. Abra qualquer app com campo de texto (chat, e-mail, anotações, documento, editor, terminal) e clique onde o texto deve entrar.
3. Com o widget desligado: aperte `Ctrl+Alt+D`, fale, faça uma pausa de ~1 segundo — revise o texto e dê Enter. Com o widget ligado: aperte o atalho ou clique no microfone, edite o texto na caixa de revisão e escolha **Copiar** ou **Colar**.

> Prefere um arquivo só? Baixe `JustSayIt-windows-x64.zip` nas [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases), extraia e rode `.\JustSayIt.exe setup`, depois `.\JustSayIt.exe run`. Prefere pip? `pipx install justsayit`.

## Requisitos

- Windows 10/11
- Python 3.10+ (o instalador instala via `winget` se necessário)
- ~75 MB a ~1,5 GB de espaço livre, dependendo do modelo Whisper escolhido

> Linux e macOS: o núcleo (VAD e Whisper) é portável, mas atalho global, bipes e instalador são focados em Windows. Contribuições são bem-vindas.

## Instalação

### Opção 1 — instalador (recomendado)

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1
```

O script cria um ambiente isolado em `%LOCALAPPDATA%\justsayit`, instala o pacote, roda o **`justsayit setup`** (idioma da interface, idioma do ditado, atalho e modelo Whisper), adiciona o comando `justsayit` ao PATH e configura o início automático com o Windows (atalho padrão: `Ctrl+Alt+D`).

Também dá para rodar direto do GitHub:

```powershell
irm https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/install.ps1 | iex
```

Opções do instalador: `-Hotkey "ctrl+shift+d"`, `-UiLanguage pt_BR`, `-Language pt`, `-Quality fast|balanced|accurate`, `-Model small`, `-Widget`, `-NoDownload`, `-NoSetup`, `-NoAutostart`, `-NoPath`.

### Opção 2 — executável

Baixe `JustSayIt-windows-x64.zip` em [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases), extraia e rode:

```powershell
.\JustSayIt.exe setup    # escolha o idioma, o atalho e baixe o modelo certo
.\JustSayIt.exe run
```

### Opção 3 — pipx / pip

```powershell
pipx install justsayit
justsayit setup
justsayit run
```

## Setup e idiomas

O `justsayit setup` é um assistente curto no terminal (também chamado pelo `install.ps1`):

1. **Idioma da interface** — English, Português (Brasil), Español, Français ou Deutsch.
2. **Idioma do ditado** — o idioma que você vai realmente falar.
3. **Atalho para começar a gravar** — escolha na lista (`Ctrl+Alt+D` por padrão) para não brigar com os atalhos do seu editor, terminal ou navegador.
4. **Qualidade do modelo** — rápido (`tiny`), equilibrado (`small`) ou preciso (`medium`).

O idioma do ditado define qual modelo Whisper é baixado, porque o Whisper tem modelos **só para inglês** (`.en`) mais rápidos e precisos, além dos multilíngues:

| Idioma do ditado | Rápido | Equilibrado | Preciso |
| --- | --- | --- | --- |
| Inglês (`en`) | `tiny.en` | `small.en` | `medium.en` |
| Qualquer outro / automático | `tiny` | `small` | `medium` |

O Whisper transcreve qualquer um dos idiomas oferecidos (`en`, `pt`, `es`, `fr`, `de`, `it`, `ja`, `zh`, `ru`) com os modelos multilíngues. As escolhas vão para o `config.json` (`ui_language`, `language`, `model`, `hotkey`) e o modelo é baixado uma única vez.

Rode de novo quando trocar de idioma, ou use flags em scripts:

```powershell
justsayit setup                                   # interativo
justsayit setup --ui-language pt_BR --language pt --quality accurate
justsayit setup --language pt --hotkey "ctrl+alt+space"
justsayit setup --language en --quality fast      # tiny.en
justsayit setup --yes                             # aceita os padrões atuais
justsayit setup --language pt --no-download       # só salva as configurações
```

Para traduzir só uma execução sem mexer no config: `justsayit --ui-language pt_BR doctor` ou `JUSTSAYIT_UI_LANGUAGE=pt_BR`.

## Uso

```powershell
justsayit run          # fica em segundo plano esperando o atalho (Ctrl+Alt+D)
justsayit widget       # abre o widget flutuante (clique para gravar e colar)
justsayit once         # grava uma fala, transcreve, cola e sai
justsayit setup        # escolhe idioma da interface/ditado, atalho e modelo Whisper
justsayit devices      # lista microfones (para definir "device" no config)
justsayit doctor       # checa dependências, microfone, modelo, widget e atalho
justsayit config --open
```

Durante a gravação:

| Ação | O que acontece |
| --- | --- |
| Falar e pausar ~1 s | Para e transcreve automaticamente |
| Apertar o atalho de novo (ou clicar no widget) | Encerra a gravação na hora |
| Ficar 6 s sem falar | Cancela sem colar nada |
| Bip agudo / grave / dois graves | Começou / transcrevendo / nada detectado |

### Widget flutuante (opcional)

O widget é um cartão de vidro líquido sempre visível, renderizado em Qt (PySide6): ele captura o desktop atrás dele, aplica desfoque e refração e reage ao cursor e aos níveis reais do microfone:

| Estado | Aparência | Título |
| --- | --- | --- |
| Pronto | pílula de vidro azul, botão de microfone brilhante | `Pronto` + dica do atalho |
| Gravando | vidro avermelhado, halo rosa e barras de onda | `Ouvindo…` |
| Transcrevendo | vidro âmbar, barras âmbar | `Transcrevendo…` |
| Nada detectado | piscada cinza-ardósia | `Nada detectado` |
| Revisão | caixa de vidro expandida com texto editável e botões | `Revisar e copiar` |

O desktop atrás do cartão é capturado apenas na área do widget (com limite de frequência) e desfocado ali mesmo; em sistemas fora do Windows ou quando a captura não está disponível, usa-se um gradiente de vidro procedural. No Windows 10 2004+ o widget se exclui da captura para o vidro nunca pegar a própria imagem. O idioma da interface que você escolheu vale para todos os rótulos.

- **Clique no microfone** para começar a gravar; clique de novo (ou faça silêncio) para encerrar.
- Quando a transcrição fica pronta, o widget se expande na **caixa de revisão**: edite o texto à vontade e depois:
  - **Copiar** — coloca o texto editado na área de transferência e mostra `Copiado!` (a caixa continua aberta).
  - **Colar** — copia o texto editado, fecha a caixa, devolve o foco à janela que estava ativa antes do clique e envia `Ctrl+V`.
  - **Gravar de novo** — descarta o rascunho e começa uma nova gravação.
  - **×** ou `Esc` — fecha a caixa sem copiar.
- **Arraste** a pílula de vidro ou o cabeçalho da caixa de revisão para mover; a posição fica salva em `%LOCALAPPDATA%\justsayit\widget.json`.
- **Botão direito**: gravar/parar, abrir `config.json`, sair do widget.

Como funciona o foco: clicar no widget tira o foco do app que você estava usando. O JustSayIt monitora a janela em primeiro plano (ignorando as próprias janelas) e, antes de colar, chama `SetForegroundWindow` para devolver o foco ao app anterior e só então envia o `Ctrl+V`.

Com o widget **desligado** (o padrão) nada muda: o atalho grava, para no silêncio e cola na hora.

Para abrir junto com o `justsayit run` (inclusive no início automático):

```powershell
justsayit config --set widget=true
# ou, uma vez só:
justsayit run --widget
```

> O widget usa Qt (PySide6), instalado como dependência normal do `justsayit`. Se o Qt não conseguir iniciar (o `justsayit doctor` avisa), use só o atalho global.

### Em qualquer app

1. `justsayit run` (ou o início automático do Windows) e, se quiser, `justsayit widget`.
2. Abra qualquer app com campo de texto — chat, e-mail, anotações, documento, editor, navegador, terminal — e clique onde o texto deve entrar.
3. Com o widget desligado: aperte `Ctrl+Alt+D`, fale, espere o texto aparecer.
4. Com o widget ligado: aperte `Ctrl+Alt+D` ou clique no microfone, edite o texto na caixa de revisão e escolha **Copiar** ou **Colar**.
5. Revise e envie.

A maioria dos apps aceita `Ctrl+V` para colar. Se algum app ou terminal não aceitar, use `"paste_mode": "shift+insert"` ou `"type"`. No Windows, se o app de destino roda como administrador, o JustSayIt também precisa rodar como administrador.

### Enviar direto por CLI

```json
{
  "run_command": "python C:\\path\\to\\my_script.py",
  "run_cwd": "C:\\path\\to\\your\\project"
}
```

Cada ditado acrescenta o texto como último argumento desse comando na pasta indicada — use para o seu próprio script de notas, um app de tarefas ou qualquer CLI.

## Configuração

Arquivo: `%APPDATA%\justsayit\config.json` (criado no primeiro uso).

| Chave | Padrão | Descrição |
| --- | --- | --- |
| `ui_language` | `en` | Idioma da interface: `en`, `pt_BR`, `es`, `fr`, `de` ou `auto` (sistema) |
| `hotkey` | `ctrl+alt+d` | Atalho global (sintaxe da lib `keyboard`) |
| `suppress_hotkey` | `true` | Não deixa o atalho chegar no app em foco |
| `widget` | `false` | Abre o widget flutuante junto com o `justsayit run` |
| `model` | `small.en` | `tiny`, `base`, `small`, `medium`, `large-v3` (+ `.en` para só inglês) |
| `language` | `en` | Idioma do ditado (`auto` detecta; veja `justsayit setup`) |
| `device` | `null` | Microfone (número ou nome) |
| `vad` | `webrtc` | `webrtc` ou `energy` (reserva) |
| `vad_aggressiveness` | `2` | 0–3; aumente em ambiente ruidoso |
| `silence_ms` | `1000` | Silêncio que encerra a fala |
| `start_timeout_s` | `6` | Tempo esperando você começar a falar |
| `max_record_s` | `120` | Duração máxima de uma gravação |
| `initial_prompt` | frase neutra do dia a dia | Vocabulário que ajuda o Whisper com nomes e termos que você usa sempre |
| `paste_mode` | `ctrl+v` | `ctrl+v`, `shift+insert` ou `type` |
| `beep` | `true` | Bipes de feedback |
| `run_command` / `run_cwd` | `null` | Enviar por um comando CLI (texto acrescentado como último argumento) |
| `compute_type` | `int8` | `int8` (CPU), `float16`/`int8_float16` (GPU) |

Definir pela linha de comando:

```powershell
justsayit config --set model=medium --set hotkey="ctrl+shift+d"
```

## Como funciona

```
┌──────────┐   ┌────────────────┐   ┌──────────────────┐   ┌────────────────┐
│ hotkey / │ → │ 16 kHz capture │ → │ VAD (WebRTC)     │ → │ faster-whisper │
│ widget   │   │ sounddevice    │   │ speech / silence │   │ int8 on CPU    │
└──────────┘   └────────────────┘   └──────────────────┘   └────────┬───────┘
                                                                    │
                                                                    ↓
                                                     ┌────────────────────────────┐
                                                     │ paste (pyperclip + Ctrl+V) │
                                                     │ or any CLI command         │
                                                     └────────────────────────────┘
```

| Módulo | Responsabilidade |
| --- | --- |
| `src/justsayit/audio.py` | Captura, VAD WebRTC (com reserva por energia), corte de silêncio |
| `src/justsayit/asr.py` | Carregamento do modelo e transcrição |
| `src/justsayit/app.py` | Estado do ditado (ocioso/gravando/transcrevendo) e gancho de pré-visualização |
| `src/justsayit/setup.py` | Regras idioma → modelo Whisper e o assistente `setup` |
| `src/justsayit/i18n.py` + `locales/` | Mensagens traduzíveis da interface (inglês como reserva) |
| `src/justsayit/output.py` | Colagem, digitação, bipes e envio por CLI |
| `src/justsayit/focus.py` | Lembrar a última janela externa e devolver o foco antes do `Ctrl+V` |
| `src/justsayit/widget.py` + `qt_widget.py` | Entrada do widget flutuante e interface Qt: clique/arrastar/menu, caixa de revisão com texto editável, Copiar/Colar |
| `src/justsayit/material_engine.py` + `glass_config.py` + `backdrop.py` | Renderizador de vidro líquido: fundo real da tela, desfoque/refração e ajustes do material |
| `src/justsayit/cli.py` | `run`, `widget`, `once`, `file`, `devices`, `config`, `autostart`, `doctor`, `setup` |

## Desenvolvimento

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check src tests
powershell -ExecutionPolicy Bypass -File build.ps1   # gera o .exe
```

O `tests/test_readme.py` mantém a documentação em sincronia: toda tradução linka todas as outras, mantém os mesmos títulos, o mesmo cabeçalho (logo e badges) e os mesmos comandos do README em inglês.

## Traduções

- **Interface**: crie `src/justsayit/locales/<codigo>.py` com as mesmas chaves de `en.py`, registre em `locales/__init__.py` e `i18n.py`. O `pytest` garante que todo catálogo tem as mesmas chaves e marcadores do inglês.
- **READMEs**: o `README.md` em inglês é a fonte; as traduções ficam em `README.pt-BR.md`, `README.es.md`, `README.fr.md`, `README.de.md`, `README.zh-CN.md`, `README.ja.md` e `README.ko.md`. Copie o `README.md`, traduza, adicione o idioma à lista no topo de todos os READMEs e rode `pytest` (o `tests/test_readme.py` confere estrutura, links e comandos).
- **Instalador (`install.ps1`)**: somente em inglês, como na maioria dos instaladores open source para Windows.

## Solução de problemas

| Sintoma | Causa provável / solução |
| --- | --- |
| Não cola no app em foco | Cursor fora do campo de texto, ou app/terminal sem `Ctrl+V`: use `shift+insert`/`type`. Se o app de destino roda como administrador, o JustSayIt também precisa. |
| Widget cola no lugar errado | O foco volta para a última janela ativa antes do clique; se ela foi fechada/minimizada, o texto cai na janela atual. Com o widget ligado, confira o texto na caixa de revisão antes de clicar em Colar. |
| A transcrição veio com erro | Com o widget ligado, edite na caixa de revisão antes de Copiar/Colar. Senão, use um modelo maior ou inclua termos em `initial_prompt`. |
| Widget não abre | O Qt (PySide6) não conseguiu iniciar (o `justsayit doctor` avisa); reinstale o app ou rode `pip install PySide6`, ou use o atalho global. |
| Não ouve nada | `justsayit devices` e defina `device`; teste `vad_aggressiveness: 1`. |
| Corta a fala no meio | Aumente `silence_ms` (ex.: 1500). |
| Erra palavras | Use `model: medium` e inclua os termos em `initial_prompt`. |
| Ditado em português com resultados estranhos | Pode ser um modelo só de inglês: rode `justsayit setup` (ou `justsayit doctor` para ver o aviso). |
| Atalho não funciona | Outro app usa `Ctrl+Alt+D`; troque para `ctrl+shift+d` ou `f9` com `justsayit config --set hotkey=ctrl+shift+d`. |
| Primeira execução demora | É o download do modelo Whisper (uma vez só). |

Log: `%LOCALAPPDATA%\justsayit\justsayit.log`.

## Roadmap

- [x] Widget flutuante clicável, com estados por cor e restauração de foco antes do `Ctrl+V`
- [x] Caixa de revisão em vidro líquido no widget: editar a transcrição e então Copiar ou Colar (com o widget desligado continua colando sozinho)
- [x] Traduções da interface (English, Português, Español, Français, Deutsch) e escolha do modelo Whisper pelo idioma
- [ ] Janela de preferências (microfone, atalho, modelo) sem editar JSON
- [ ] Suporte a push-to-talk (segurar o atalho)
- [ ] Ícone na bandeja com estado (ouvindo / transcrevendo)
- [ ] Empacotamento para Linux/macOS
- [ ] Pós-processamento opcional (pontuação, comandos falados)

## Contribuindo

Leia [CONTRIBUTING.md](CONTRIBUTING.md) (em inglês). Ideias, bugs e PRs são bem-vindos — abra uma issue.

## Licença

[MIT](LICENSE) © Pedro Furlani
