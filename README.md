# Expert-em-Elabora-o-de-Relat-rio-Anual---3-Setor

## Squad Relatório Anual: Claude + Codex

Os dois modelos leem as mesmas regras (`AGENTS.md`), os mesmos papéis e os mesmos dados. Um escreve, o outro revisa.

## Instalar
Você precisa do Claude Code, do Codex CLI, de Python 3 e de um terminal com Bash (no Windows, use o WSL).

```bash
npm install -g @openai/codex
```

```bash
codex login
```

## Usar
Abra um terminal **dentro desta pasta**.

- No Claude Code: rode `claude` e digite `/relatorio-anual`.
- No Codex: rode `codex`, confirme que confia na pasta e peça "use a skill relatorio-anual". Sem essa confiança, o Codex pode ignorar os agentes em `.codex/`.

O líder chama o outro modelo ao fim de cada seção. Para pedir uma revisão manualmente:

```bash
squad/bin/revisar.sh codex projeto/secoes/01-exemplo.md
```

Cada modelo consome a sua própria conta (Anthropic e OpenAI).

## Pastas
- `projeto/dados-brutos/`: planilhas e anotações recebidas (fora do Git)
- `projeto/fatos.csv`: cada número ou depoimento, com fonte e consentimento
- `projeto/secoes/` e `projeto/revisoes/`: textos e pareceres
- `projeto/estado.md`: onde o trabalho parou e com quem está
- `squad/papeis/`: edite aqui um especialista; a mudança vale para os dois modelos

Para um novo relatório, copie a pasta e limpe `projeto/`.

**Privacidade:** retire CPF, endereços, laudos e contatos antes de incluir dados. O conteúdo é enviado à Anthropic e à OpenAI.

**Atenção:** se este repositório for público, não envie o conteúdo real de `projeto/` (fatos, briefing, seções e revisões). Torne-o privado antes ou mantenha esses arquivos só no seu computador. O `.gitignore` protege apenas `projeto/dados-brutos/`.
