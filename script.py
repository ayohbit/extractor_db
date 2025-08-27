import os
import subprocess
import time
import pyautogui
import pytesseract
import pandas as pd
from PIL import Image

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
            time.sleep(2)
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

def capturar_tabela(scrolls=5, delay=2):
    """
    Captura screenshots da tela rolando para baixo
    e aplica OCR para extrair código e descrição.
    """
    resultados = []

    for i in range(scrolls):
        # Tirar screenshot da tela inteira
        screenshot = pyautogui.screenshot()
        screenshot.save("screenshot.png")

        # Usar OCR para extrair texto
        texto = pytesseract.image_to_string(Image.open("screenshot.png"), lang="por")

        # Quebrar em linhas
        for linha in texto.split("\n"):
            if linha.strip() == "":
                continue
            # Tenta separar código e descrição
            partes = linha.split(" ", 1)  # separa só a primeira ocorrência
            if len(partes) == 2:
                codigo, descricao = partes
                resultados.append([codigo.strip(), descricao.strip()])

        # Rolar para baixo
        pyautogui.scroll(-500)  
        time.sleep(delay)

    return resultados

# Captura dados rolando a tabela
dados = capturar_tabela(scrolls=10)

# Salva em CSV
df = pd.DataFrame(dados, columns=["Código", "Descrição"])
df.to_csv("catalogo.csv", index=False, encoding="utf-8-sig")

print("Dados salvos em catalogo.csv")
