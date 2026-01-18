# Atividade Pratica Seis — Escola da Nuvem

Conteúdo desta pasta (exige execução interativa):
- `gerador_senhas.py` — gera senhas aleatórias (letras, números, símbolos). Pede tamanho e se usar símbolos.
- `random_user.py` — busca um usuário fictício via API Random User Generator; agora pede confirmação do usuário antes de executar (pressione Enter para buscar ou digite `sair` para cancelar).
- `consulta_cep.py` — consulta dados de um CEP via ViaCEP e exibe logradouro, bairro, cidade e UF.
- `cotacao_moeda.py` — consulta cotação via AwesomeAPI (ex.: `USD-BRL`) e exibe valor atual, máxima, mínima e data/hora.
- `run_all.py` — runner que executa os quatro scripts em sequência; exige terminal interativo (TTY).
- `start_interactive.sh` — script auxiliar executável que inicia o `run_all.py` (ajuda a começar rapidamente).
- `demo_run.py` — demonstração NÃO interativa: chama as funções diretamente com exemplos (útil para testes automatizados ou demonstrações quando não há TTY).
- `requirements.txt` — dependência opcional `requests` para requisições HTTP (há fallback para `urllib`).

Importante — modo interativo
- Todos os scripts principais e o `run_all.py` foram configurados para executar apenas em modo interativo (TTY). Isso evita bloqueios por prompts quando executados por runners automatizados.
- Se você executar em ambiente não interativo, os scripts irão imprimir uma mensagem curta explicando que exigem um terminal interativo e então sairão.

Executando interativamente (no seu terminal)
1. Abrir um terminal e navegar até esta pasta:

```bash
cd /home/delfino/PyCharmMiscProject/atividade-pratica-seis-escola-da-nuvem
```

2. (Opcional) Criar/ativar virtualenv e instalar dependências:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

3. Executar o runner interativo (recomendado):

```bash
./start_interactive.sh
```
ou
```bash
python3 run_all.py
```

Comportamento interativo: o `run_all.py` chamará cada script em sequência e você deverá fornecer inputs quando solicitado.

Prompt importante — `random_user.py`
- Agora o `random_user.py` pede uma confirmação antes de realizar a requisição externa. Quando o runner chegar neste passo, você verá o prompt:

```
Pressione Enter para buscar um usuario aleatorio (ou digite 'sair' para cancelar):
```
- Pressione Enter para realizar a busca. Digite `sair` (ou `s`) e pressione Enter para cancelar a operação.

Modo de demonstração (non-interactive)
- Se você precisa de uma execução automática (por exemplo para mostrar rapidamente o resultado sem TTY), use `demo_run.py`:

```bash
python3 demo_run.py
```

- `demo_run.py` chama as funções internas com exemplos e imprime os resultados; ele não altera os scripts interativos.

Dicas rápidas
- Se uma chamada a API falhar, verifique sua conexão de internet e se as APIs externas estão acessíveis.
- `requirements.txt` contém `requests` para maior robustez nas requisições HTTP; sem `requests` os scripts usam `urllib` como fallback.

Problemas comuns
- "Modo nao interativo" — significa que você está executando em um contexto sem TTY; abra um terminal normal e execute `./start_interactive.sh`.
- Se um script ficar esperando entrada, confira se está no terminal correto e se você digitou Enter após a resposta.

Contribuições / ajustes
- Se quiser que eu adicione um `--demo` flag em cada script para permitir execução não interativa com argumentos, eu posso implementar isso.
- Se quiser mensagens em outro idioma ou prompts distintos, posso alterar conforme preferir.

---
Atualizado: agora o `random_user.py` aguarda confirmação do usuário antes de efetuar a requisição externa.
