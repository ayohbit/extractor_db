# Automação de Execução e Extração de Catálogo

Este script Python automatiza a execução de um programa de catálogo(baixecatalogo.com.br) localizado em pastas específicas no diretório `C:\ProgramData` e realiza a extração de dados de uma tabela exibida na tela usando capturas de tela (screenshots), OCR (Reconhecimento Óptico de Caracteres) e salvamento em um arquivo CSV.

## Descrição

O script faz o seguinte:
1. Lista pastas no diretório `C:\ProgramData` que começam com "Catalogo" (case-insensitive).
2. Permite que o usuário selecione uma pasta via entrada no console.
3. Executa o arquivo `CallCatalogoExpresso.exe` na pasta selecionada.
4. Manipula interações automáticas com a interface gráfica (usando `pyautogui`) para lidar com pop-ups e confirmações.
5. Após a execução do catálogo, captura screenshots da tela enquanto rola para baixo, aplica OCR para extrair códigos e descrições de uma tabela presumida na tela.
6. Salva os dados extraídos em um arquivo CSV chamado `catalogo.csv`.

## Requisitos

- Python 3.x
- Bibliotecas Python:
  - `os`
  - `subprocess`
  - `time`
  - `pyautogui`
  - `pytesseract`
  - `pandas`
  - `PIL` (Pillow)
- Tesseract OCR instalado e configurado:
  - Baixe e instale o Tesseract em `C:\Program Files\Tesseract-OCR\tesseract.exe` (ou ajuste o caminho no código).
  - Certifique-se de que o idioma português (`por`) está instalado para o OCR.
- O diretório `C:\ProgramData` deve conter pastas começando com "Catalogo" e o executável `CallCatalogoExpresso.exe` dentro delas.
- A tela deve exibir a tabela do catálogo após a execução do programa para que a extração funcione corretamente.

## Instalação

1. Instale o Python se não estiver instalado.
2. Instale as dependências via pip:
   ```
   pip install pyautogui pytesseract pandas pillow
   ```
3. Instale o Tesseract OCR:
   - Baixe do site oficial: https://github.com/tesseract-ocr/tesseract
   - Adicione o suporte ao idioma português baixando o arquivo `por.traineddata` e colocando-o na pasta `tessdata` do Tesseract.

## Uso

1. Execute o script:
   ```
   py script.py
   ```
2. O script listará as pastas disponíveis. Digite o número da pasta desejada (ou 0 para sair).
3. O programa executará o catálogo e manipulará as interações automáticas.
4. Após a execução, o script capturará dados da tela e salvará em `catalogo.csv` no diretório atual.

**Exemplo de saída:**
- Pastas listadas no console.
- Execução do executável.
- Arquivo CSV gerado com colunas "Código" e "Descrição".

## Como Funciona

### Parte 1: Execução do Catálogo
- Verifica e lista pastas em `C:\ProgramData`.
- Executa `CallCatalogoExpresso.exe` na pasta selecionada.
- Usa `pyautogui` para pressionar teclas (ex: Enter) para confirmar ações.
- (Opcional, comentado: Trata pop-ups de atualização com setas e enters.)

### Parte 2: Extração de Dados
- Configura o caminho do Tesseract.
- Função `capturar_tabela(scrolls=5, delay=2)`:
  - Captura screenshots da tela inteira.
  - Aplica OCR com `pytesseract` para extrair texto em português.
  - Processa linhas de texto, separando em código e descrição.
  - Rola para baixo (`pyautogui.scroll(-500)`) e repete por um número definido de scrolls.
- Cria um DataFrame com Pandas e salva em CSV.

## Limitações
- Dependente da resolução e layout da tela: A extração via screenshot assume que a tabela está visível e formatada de forma simples (código seguido de descrição).
- OCR pode falhar com textos borrados, fontes não padrão ou ruído na imagem. Ajuste o parâmetro `lang="por"` se necessário.
- Não há tratamento de erros avançado para falhas no OCR ou na execução do executável.
## Licença
Este script é de domínio público. Use por sua conta e risco.
