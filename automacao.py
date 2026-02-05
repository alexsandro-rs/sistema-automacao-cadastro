import pyautogui
import time
import pandas

# pyautogui.click = clicar
# pyautogui.press = precionar teclas
# pyautogui.write = escrever
# pyautogui.hotkey = atalho do teclado (ctrl + c)
# pyautogui.PAUSE = pausa entre um comando e outro
# time.sleep(valor) = pausa entre uma linha e outra (específica em algum momento)
# pyautogui.position() = mostrar posição da tela (x + y)
# pyautogui.scroll(valor + ou -) = Tela cima ou baio (n° negativo = baixo / n° positivo = cima)

# Abertura do navegador e site
pyautogui.PAUSE = 1
pyautogui.press('win')
pyautogui.write('chrome')
pyautogui.press('enter')
pyautogui.write('http://localhost:5173/') # Link do site a ser acessado 
pyautogui.press('enter')

time.sleep(2)

# Acesso ao sistema
pyautogui.click(x=2763, y=537)
pyautogui.write('alexsandro@suamarca.com')
pyautogui.press('tab')
pyautogui.write('123')
pyautogui.press('enter')

time.sleep(2)

# Preenchimento do formulário a partir da base de dados
tabela = pandas.read_csv(
    "dados.csv",
    sep=";",        
    skipinitialspace=True  # remove espaços após o ;
)

tabela.columns = tabela.columns.str.strip()

print(tabela.columns)

for _, linha in tabela.iterrows():
   
    pyautogui.click(x=2610, y=454)
    
    Codigo_Produto = linha['Codigo_Produto']
    pyautogui.write(str(Codigo_Produto))
    pyautogui.press('tab')
    
    Marca = linha['Marca']
    pyautogui.write(str(Marca))
    pyautogui.press('tab')

    Tipo = linha['Tipo']
    pyautogui.write(str(Tipo))
    pyautogui.press('tab')

    Categoria = linha['Categoria']
    pyautogui.write(str(Categoria))
    pyautogui.press('tab')

    Preco_Unitario = linha['Preco_Unitario']
    pyautogui.write(str(Preco_Unitario))
    pyautogui.press('tab')

    Custo = linha['Custo']
    pyautogui.write(str(Custo))
    pyautogui.press('tab')

    Observacoes = linha['Observacoes']
    pyautogui.write(str(Observacoes))
    pyautogui.press('tab')
    
    pyautogui.press('enter')   
    time.sleep(1)
    pyautogui.press('enter')
