import os
import subprocess
import time
import pyautogui
import pytesseract
import pandas as pd
from PIL import Image
import re

def list_and_execute_catalog():
    program_data_path = r"C:\ProgramData"
    
    if not os.path.exists(program_data_path):
        print(f"A pasta {program_data_path} não existe.")
        return
    
    catalog_folders = [
        f for f in os.listdir(program_data_path)
        if os.path.isdir(os.path.join(program_data_path, f))
        and f.lower().startswith("catalogo")
    ]
    
    if not catalog_folders:
        print("Nenhuma pasta começando com 'Catalogo' foi encontrada.")
        return
    
    print("\nPastas encontradas que começam com 'Catalogo':")
    for i, folder in enumerate(catalog_folders, 1):
        print(f"{i}. {folder}")
    
    try:
        choice = int(input("\nDigite o número da pasta que deseja selecionar (0 para sair): "))
        
        if choice == 0:
            print("Saindo...")
            return
        
        if 1 <= choice <= len(catalog_folders):
            selected_folder = catalog_folders[choice - 1]
            folder_path = os.path.join(program_data_path, selected_folder)
            
            exe_file1 = "CallCatalogoExpresso.exe"
            exe_path1 = os.path.join(folder_path, exe_file1)
            
            if not os.path.exists(exe_path1):
                print(f"O arquivo '{exe_file1}' não foi encontrado em '{folder_path}'.")
                return
            
            try:
                subprocess.run([exe_path1], check=True)
                print(f"Arquivo '{exe_file1}' executado com sucesso em '{folder_path}'.")
            except subprocess.CalledProcessError:
                print(f"Erro ao executar o arquivo '{exe_file1}'.")
                return
            
    ########## TRATANDO O POP-UP DE ATUALIZAÇAO DO CATALOGO ##########

    # espera 10 segundos para o pop-up de atualizaçao aparecer
            # time.sleep(10)
            
    # pressiona seta esquerda + enter (confirmar "Sim")

            # pyautogui.press("left")
            # pyautogui.press("enter")
            
    # espera mais 10 segundos para concluir atualização
            # time.sleep(10)
            # print("Esperou 10 segundos após confirmar a atualização.")
            
            # pressiona enter novamente após concluir a atualização
            # pyautogui.press("enter")

    ########## FINALIZAÇAO DA LOGICA DO POP-UP DE ATUALIZAÇAO ##########

            time.sleep(4)
            pyautogui.press("enter")
            time.sleep(3)
            pyautogui.press("enter")
            time.sleep(3)
            pyautogui.press("enter")

            print("Catálogo executado com sucesso.")
            return
        else:
            print("Número inválido.")
            return
    
    except ValueError:
        print("Processo finalizado indevidamente")
        return

if __name__ == "__main__":
    list_and_execute_catalog()

## INICIO DA EXTRAÇAO

    print("Processo de extraçao iniciado")

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Lista de categorias possíveis
CATEGORIAS = [
    "Código", "Descrição", "Nº Conversão", "Aplicação", "Ano", "Eixo", 
    "Especificações", "Grupo", "Histórico de substituições", 
    "Mais informações", "Sugestão de produtos"
]

def extrair_por_categoria(texto):
    """Separa blocos de texto por categoria detectada."""
    linhas = [l.strip() for l in texto.split("\n") if l.strip()]
    dados = {cat: "" for cat in CATEGORIAS}  # garante todas as chaves
    categoria_atual = None
    buffer = []

    for linha in linhas:
        if any(cat in linha for cat in CATEGORIAS if cat not in ["Código", "Descrição"]):
            if categoria_atual and buffer:
                dados[categoria_atual] = " | ".join(buffer).strip()
            categoria_atual = next(cat for cat in CATEGORIAS if cat in linha)
            buffer = []
        else:
            if categoria_atual:
                buffer.append(linha)

    if categoria_atual and buffer:
        dados[categoria_atual] = " | ".join(buffer).strip()

    return dados

def extrair_dados_item():
    """Captura OCR da tela inteira e organiza por categorias encontradas."""
    screenshot = pyautogui.screenshot()
    screenshot.save("screenshot_item.png")

    texto = pytesseract.image_to_string(Image.open("screenshot_item.png"), lang="por")
    dados = extrair_por_categoria(texto)

    # Código + Descrição
    match = re.search(r"(\d{3,}-[A-Z0-9]+)\s+(.*)", texto)
    if match:
        dados["Código"], dados["Descrição"] = match.groups()
    else:
        dados["Código"], dados["Descrição"] = "", ""

    return dados

def capturar_catalogo(itens=50, delay=2):
    """Percorre catálogo item a item usando seta para baixo."""
    resultados = []
    for i in range(itens):
        dados_item = extrair_dados_item()
        resultados.append(dados_item)
        pyautogui.press("down")
        time.sleep(delay)
    return resultados

print("Processo de extração iniciado...")

dados = capturar_catalogo(itens=5, delay=2)

# Cria DataFrame garantindo todas as colunas na mesma ordem
df = pd.DataFrame(dados, columns=CATEGORIAS)
df.to_csv("catalogo_detalhado.csv", index=False, encoding="utf-8-sig")

print("Extração concluída em catalogo_detalhado.csv")