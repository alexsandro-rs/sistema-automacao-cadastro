import pyautogui
import time

time.sleep(5) #esperar 5 segundo até indicar a posição do mouse
print(pyautogui.position()) #imprime no terminal a posição do mouse

# Para pegar a posição correta do clique, execute o codigo, vá até a tela que deseja e posicione o mouse
# no lugar que será clicado. Agurde 5 seundos e volte para o VS Code, no terminal aparecerá o local exato.abs
# EX: Point(x=3160, y=288)