from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QColor, QPen, QFont
from PyQt6.QtCore import Qt, QRectF

# Constantes visuais para o painel neural
RAIO_NEURONIO = 30
RAIO_NEURONIO_ATIVO = 36
COR_NEURONIO_VAZIO = QColor(60, 60, 70)
COR_LINHA_REDE = QColor(180, 180, 200, 90)

class PainelNeuronios(QWidget):
    """Desenha as 9 posições do tabuleiro como neurônios de uma rede.
    Cada neurônio acende com uma cor entre vermelho (jogada ruim para a IA)
    e verde (jogada boa para a IA) conforme o Minimax vai avaliando as
    posições, imitando uma rede 'pensando'."""

    def __init__(self):
        super().__init__()
        self.setMinimumSize(320, 320)
        self.pontuacoes = {}         # Dicionário para armazenar pontuações de cada casa
        self.posicao_atual = None    # Qual neurônio está sendo analisado agora
        self.posicao_escolhida = None# Qual neurônio a IA escolheu no final

    # Prepara o painel para iniciar uma nova rodada de análises
    def iniciar_analise(self):
        self.pontuacoes = {}
        self.posicao_atual = None
        self.posicao_escolhida = None
        self.update()  # Força a tela a redesenhar

    # Adiciona a pontuação calculada pelo Minimax para uma posição específica
    def adicionar_avaliacao(self, posicao, pontuacao):
        self.pontuacoes[posicao] = pontuacao
        self.posicao_atual = posicao
        self.update()  # Atualiza o visual para mostrar o neurônio ativo

    # Marca a escolha definitiva da IA e destaca o neurônio vencedor
    def mostrar_escolha(self, posicao, pontuacao):
        self.posicao_escolhida = posicao
        self.posicao_atual = None
        self.update()

    # CORRIGIDO: O método reiniciar agora está corretamente no nível da classe
    def reiniciar(self):
        self.pontuacoes = {}
        self.posicao_atual = None
        self.posicao_escolhida = None
        self.update()

    # Converte a pontuação numérica do Minimax em uma cor (Vermelho = Ruim, Verde = Bom)
    def cor_para_pontuacao(self, pontuacao):
        intensidade = max(-1.0, min(1.0, pontuacao / 10))
        if intensidade >= 0:
            # Verde para pontuações positivas (boas)
            return QColor.fromRgbF(1 - intensidade, 1, 1 - intensidade)
        intensidade = -intensidade
        # Vermelho para pontuações negativas (ruins)
        return QColor.fromRgbF(1, 1 - intensidade, 1 - intensidade)

    # Calcula a coordenada X e Y exata onde cada neurônio deve ser desenhado na tela
    def centro_neuronio(self, posicao):
        linha, coluna = divmod(posicao, 3)
        espaco_x = self.width() / 4
        espaco_y = self.height() / 4
        return espaco_x * (coluna + 1), espaco_y * (linha + 1)

    # Função nativa do PyQt responsável por desenhar formas geométricas na tela
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing) # Suaviza as bordas

        # Pega o centro dos 9 neurônios
        centros = [self.centro_neuronio(i) for i in range(9)]

        # Desenha as linhas conectando todos os neurônios (imitando uma rede sináptica)
        painter.setPen(QPen(COR_LINHA_REDE, 1))
        for i in range(9):
            for j in range(i + 1, 9):
                painter.drawLine(int(centros[i][0]), int(centros[i][1]), int(centros[j][0]), int(centros[j][1]))

        # Configura a fonte para os números dentro dos neurônios
        fonte = QFont()
        fonte.setPointSize(10)
        fonte.setBold(True)
        painter.setFont(fonte)

        # Desenha cada um dos 9 neurônios
        for i in range(9):
            x, y = centros[i]
            # Se for o neurônio ativo da vez, ele fica maior
            raio = RAIO_NEURONIO_ATIVO if i == self.posicao_atual else RAIO_NEURONIO

            # Define a cor do neurônio com base na pontuação avaliada
            if i in self.pontuacoes:
                cor = self.cor_para_pontuacao(self.pontuacoes[i])
            else:
                cor = COR_NEURONIO_VAZIO

            # Borda dourada se for a escolha final da IA, ou branca nos demais
            borda = QPen(QColor(255, 215, 0) if i == self.posicao_escolhida else QColor(255, 255, 255))
            borda.setWidth(4 if i == self.posicao_escolhida else 1)
            painter.setPen(borda)
            painter.setBrush(cor)
            
            # Desenha o círculo do neurônio
            painter.drawEllipse(QRectF(x - raio, y - raio, raio * 2, raio * 2))

            # Escreve a pontuação (ou "?" se ainda não foi avaliado) dentro do neurônio
            texto = str(self.pontuacoes[i]) if i in self.pontuacoes else "?"
            painter.setPen(QColor(20, 20, 20) if cor.lightnessF() > 0.5 else QColor(255, 255, 255))
            painter.drawText(QRectF(x - raio, y - raio, raio * 2, raio * 2), Qt.AlignmentFlag.AlignCenter, texto)