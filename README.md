# Automação de Cadastro de Produtos

## 📌 Sobre o Projeto
Este projeto tem como objetivo **automatizar o cadastro de produtos em um sistema web** utilizando **Python** e a biblioteca **PyAutoGUI**.  
A automação abre o navegador, acessa o sistema, realiza login automaticamente e cadastra os produtos a partir de uma base de dados em **CSV**.

---

## 🛠 Tecnologias Utilizadas
- [Python 3.x](https://www.python.org/)
- [PyAutoGUI](https://pyautogui.readthedocs.io/en/latest/) → automação de cliques e digitação
- [Pandas](https://pandas.pydata.org/) → manipulação da base de dados
- [Time](https://docs.python.org/3/library/time.html) → controle de intervalos de execução

---

## 📂 Estrutura do Projeto
```
├── codigo.py        # Script principal que realiza o login e cadastro dos produtos
├── auxiliar.py      # Script auxiliar para capturar posições de clique na tela
├── produtos.csv     # Base de dados com os produtos a serem cadastrados
```

---

## 📊 Base de Dados (`produtos.csv`)
O arquivo CSV contém os produtos que serão cadastrados automaticamente.  
As colunas esperadas são:

- **codigo** → Código do produto  
- **marca** → Marca do produto  
- **tipo** → Tipo ou modelo  
- **categoria** → Categoria do produto  
- **preco_unitario** → Preço de venda  
- **custo** → Custo de aquisição  
- **obs** → Observações  

---

## 🚀 Como Executar

1. **Clone o repositório** ou baixe os arquivos.  
   ```bash
   git clone <seu-repositorio>
   cd <pasta-do-projeto>
   ```

2. **Instale as dependências**:  
   ```bash
   pip install pyautogui pandas
   ```

3. **Prepare o CSV** com os produtos no formato esperado.

4. **Execute o script principal**:  
   ```bash
   python codigo.py
   ```

⚠️ **Importante:**  
- Não mexa no computador durante a execução do script, pois o PyAutoGUI controla o mouse e teclado.  
- O `auxiliar.py` pode ser usado para capturar coordenadas da tela, caso seja necessário ajustar cliques.

---

## 📌 Exemplo de Uso do `auxiliar.py`
Se precisar ajustar as posições dos cliques, rode:
```bash
python auxiliar.py
```
Após 5 segundos, ele exibirá no terminal as coordenadas atuais do mouse.

---

## 📄 Licença
Este projeto é de uso educacional.
