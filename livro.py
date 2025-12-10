class Livro_geral():
    def __init__(self, cor_capa, nome, ano_lancamento, quant_pag) -> None:
        self.cor_capa = cor_capa
        self.nome = nome
        self.ano_lancamento = ano_lancamento
        self.quant_pag = quant_pag

    def descrever(self):
        return f"Este é um livro que contém {self.cor_capa}, tem um nome: {self.nome}, seu ano de lançamento foi {self.ano_lancamento} e sua quantidade de páginas é {self.quant_paginas}"
    
class Livro_romance(Livro_geral):
    def __init__(self, cor_capa=None, nome=None, ano_lancamento=None, quant_pag=None, classificacao_indicativa=None):
        if cor_capa is None:
            cor_capa = input("Digite a cor da capa do seu livro: ")
        if nome is None:
            nome = input("Digite o nome dessa obra literária: ")
        if ano_lancamento is None:
            ano_lancamento = input("Digite o ano de lançamento: ")
        if quant_pag is None:
            quant_pag = input("Digite a quantidade de páginas deste livro: ")
        if classificacao_indicativa is None:
            classificacao_indicativa = input("Digite a classificação indicativa dessa obra: ")
        
        super().__init__(cor_capa, nome, ano_lancamento, quant_pag)
        self.classificacao_indicativa = classificacao_indicativa

    def descrever2(self) -> str:
        return f"A cor da capa é {self.cor_capa}, o nome do livro é {self.nome}, o ano de lançamento é {self.ano_lancamento}, a quantidade de páginas é {self.quant_pag} e sua classificação indicativa é {self.classificacao_indicativa}"
    
    
class Livro_terror(Livro_geral):
    def __init__(self, cor_capa=None, nome=None, ano_lançamento=None, quant_pag=None, classificacao_indicativa=None, editora=None):
        if 