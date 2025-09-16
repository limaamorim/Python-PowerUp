import pyautogui
import pandas as pd
import time

#pyautogui.alert("O código vai começar. Não mexa no computador até o final.")
#pyautogui.press -> apertar uma tecla
#pyautogui.write -> escrever um texto
#pyautogui.hotkey -> apertar uma combinação de teclas
pyautogui.PAUSE = 0.5

#Passo 1: Entrar no site do sjosefernando@gmail.com istema 
#abrir o navegador
pyautogui.press("win") 

pyautogui.write("chrome")
pyautogui.press("enter")


#abrir o site       
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
pyautogui.sleep(3) #espera 2 segundos pro site carregar


#Passo 2: Fazer login
#Preencher email e senha
pyautogui.click(x=551, y=302) #clicar no campo de usuário
pyautogui.write("josefernando@gmail.com")
pyautogui.press("tab") #ir para o campo de senha
pyautogui.write("123456") #preencher a senha

#Entrar no sistemaMOLO000251    
pyautogui.press("tab") #ir para o botão de entrar
pyautogui.press("enter") #pressionar o botão de entrar
pyautogui.sleep(5) #espera 3 segundos pro site carregarx    

#Passo 3: Importar a base de dados
tabela = pd.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index:
      
    pyautogui.click(x=880, y=368) #clicar no menu de produtos
    #Passo 4: Cadastrar 1 produto
    pyautogui.click(x=538, y=211) #clicar no campo de usuário
    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(codigo)

    pyautogui.press("tab") #ir para o campo de descrição
    marca = tabela.loc[linha, "marca"]
    pyautogui.write(marca)

    pyautogui.press("tab") #ir para o campo de tipo
    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write(tipo)

    pyautogui.press("tab") #ir para o campo de categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)

    pyautogui.press("tab") #ir para o campo de preço unitário
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco_unitario)

    pyautogui.press("tab") #ir para o campo de custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo) 

    pyautogui.press("tab") #ir para o campo de estoque
    obs = str(tabela.loc[linha, "obs"])
    if obs == "nan":
        obs = "Sem observação"
    pyautogui.write(obs)

    pyautogui.press("tab") #ir para o campo de observação
    pyautogui.click(x=634, y=707)