# Renomeador de Arquivos JPG

## Visão Geral
Este script renomeia arquivos em uma pasta especificada pelo usuário, garantindo que cada item termine com a extensão `.jpg`. Pastas são ignoradas e nenhum arquivo existente será sobrescrito sem confirmação.

## Fluxo Principal
1. `main()` solicita o caminho da pasta, valida que ela existe e delega o trabalho.
2. `rename_files()` percorre os itens e renomeia apenas os arquivos que ainda não terminam com `.jpg`.
3. `print_summary()` exibe um relatório consolidado com tudo que foi alterado ou ignorado.

## Função a Função

### `read_target_directory() -> Path`
- **Responsabilidade:** ler o caminho informado pelo usuário, aceitar caminhos absolutos ou relativos a `C:/` e devolver um objeto `Path` normalizado.
- **Validações:** rejeita entrada vazia, expande `~` (home) e monta o caminho completo quando o usuário informa um trajeto relativo.
- **Uso típico:** chamada por `main()` antes de qualquer operação de E/S.

### `rename_files(target_dir: Path)`
- **Responsabilidade:** percorrer o diretório, renomear os arquivos e coletar estatísticas.
- **Retorno:** dicionário com quatro listas (`renamed`, `skipped_dirs`, `skipped_existing`, `already_jpg`) descrevendo o resultado.
- **Regras principais:**
  - Ignora subpastas.
  - Não renomeia arquivos que já possuem `.jpg` como extensão.
  - Evita sobrescrever arquivos de destino que já existam.

### `print_summary(target_dir: Path, summary: dict)`
- **Responsabilidade:** exibir o relatório de renomeação e listar o estado final da pasta.
- **Entradas:** recebe o diretório alvo e o dicionário retornado por `rename_files()`.
- **Saída:** imprime para stdout os arquivos renomeados, itens ignorados e a listagem final ordenada alfabeticamente.

### `main()`
- **Responsabilidade:** orquestrar o fluxo completo, tratando erros comuns (diretório inexistente, caminho inválido, permissões, etc.).
- **Tratamento de erros:** captura `ValueError`, `FileNotFoundError`, `PermissionError` e `OSError`, exibindo mensagens amigáveis.
- **Uso:** executado quando o script é chamado diretamente (`python index.py`).

## Como Executar
1. Certifique-se de ter Python 3 instalado.
2. No terminal, navegue até o diretório do projeto e rode `python index.py`.
3. Informe o caminho da pasta a renomear quando solicitado (ex.: `Users/me/Downloads` ou `Imagens/Teste`).
4. Revise o relatório mostrado no final para confirmar o que foi alterado ou ignorado.

## Observações
- Ajuste `ROOT_DEFAULT` no topo do arquivo se quiser usar outro drive como padrão.
- O script não desce em subpastas; rode-o novamente apontando para cada pasta de interesse se precisar de comportamento recursivo.
- As mensagens de saída são mantidas em português simples; ajuste conforme a necessidade do seu ambiente.
