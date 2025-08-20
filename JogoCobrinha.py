import curses  # Biblioteca para controle da interface de terminal
import time    # Usada para criar pausas (como antes de iniciar o jogo)
import random  # Usada para posicionar frutas aleatoriamente

# === Função principal do jogo, chamada pelo wrapper do curses ===
def ExibeTela(window, speedGame, desejaAumentarVelocidade):
    curses.curs_set(0)  # Oculta o cursor para deixar a interface mais limpa
    window.addstr("O jogo vai começar")
    window.refresh()
    time.sleep(2)

    # Define a cobrinha com cabeça no topo e corpo abaixo (voltada para cima)
    snake = [
        [10, 15],
        [11, 15],
        [12, 15],
        [13, 15],
    ]
    fruit = getNewFruit(window=window)  # Gera a fruta inicial
    SnakeAteFruit = False  # Flag para saber se a cobra comeu a fruta
    current_direction = curses.KEY_UP  # Direção inicial da cobra
    score = 0  # Pontuação inicial
    ultimoScoreModificado = 0

    # Loop principal do jogo
    while True:
        ConfiguraAmbiente(window=window)  # Limpa tela e desenha borda
        CreateSnake(snake=snake, window=window)  # Desenha a cobrinha
        window.addstr(0, 2, f"Pontos: {score}")
        IniciaPersonagem(personagem=fruit, window=window, char=curses.ACS_DIAMOND)  # Desenha a fruta

        # Espera por um input do jogador (dentro do tempo definido pela dificuldade)
        direction = GetNewDirection(window=window, timeout=speedGame)

        if direction is None:
            direction = current_direction  # Continua na mesma direção se nada for pressionado
        if directionIsOpossite(current_direction, direction):
            direction = current_direction  # Ignora movimentos na direção oposta

        MoveCobra(snake=snake, direction=direction, SnakeAteFruit=SnakeAteFruit)  # Move a cobra

        if actorSnakeBorder(snake=snake, window=window):
            break  # Encerra o jogo se bater na borda

        if hitFruit(snake=snake, fruit=fruit):
            fruit = getNewFruit(window=window)  # Nova fruta
            SnakeAteFruit = True
            score += 1  # Incrementa pontuação
            if (score>= 10) and desejaAumentarVelocidade is True:
             speedGame, ultimoScoreModificado = AumentaVelocidade(score = score, speedGame= speedGame, ultimoScoreModificado = ultimoScoreModificado) 
        else:
            SnakeAteFruit = False

        if SnakeHitItself(snake=snake):
            break  # Encerra se bater em si mesma
        
        current_direction = direction  # Atualiza a direção atual

    finishGame(score=score, window=window)  # Finaliza o jogo

# === Exibe tela final com pontuação e (opcionalmente) coração ===
def finishGame(score, window):
    
    height, width = window.getmaxyx()
    string = f'O resultado final foram {score} pontos'

    # Centraliza a frase na tela
    y = height // 2 
    x = (width - len(string)) // 2
    window.addstr(y, x, string)
    window.refresh()
    time.sleep(3)
def PerguntaSeAumentaVelocidade():
    while True:
        resposta = input("Digite 1 para aumentar a velocidade durante o jogo, ou 2 para manter constante: ")

        if resposta == '1':
            print("Após comer 10 frutinhas a velocidade da cobrinha irá aumentar progressivamente até um limite estabelecido.")
            time.sleep(2)
            return True

        elif resposta == '2':
            print("A velocidade não irá aumentar durante o jogo.")
            return False

        else:
            print("Você deve digitar 1 ou 2!")


def AumentaVelocidade(score, speedGame, ultimoScoreModificado):
    if score % 5 == 0 and score > ultimoScoreModificado:
        novo_speed = max(10, int(speedGame * 0.85))  # Reduz 15%, mas nunca abaixo de 10
        return novo_speed, score
    return speedGame, ultimoScoreModificado
       
        
# === Solicita ao jogador a dificuldade e retorna o tempo (timeout) correspondente ===
def EscolheDificuldade():
    dificuldade = {
        '1': 1500,
        '2': 1000,
        '3': 500,
        '4': 100,
        '5': 20,
    }
    while True:
        resposta = input("Selecione uma dificuldade de 1 a 5: ")
        dificuldadeEscolhida = dificuldade.get(resposta)
        if dificuldadeEscolhida is None:
            print("Selecione uma dificuldade de 1 a 5!!!")
        else:
            return dificuldadeEscolhida

# === Gera uma nova fruta em posição aleatória dentro da área jogável ===
def getNewFruit(window):
    height, width = window.getmaxyx()
    return [random.randint(1, height - 2), random.randint(1, width - 2)]


# === Verifica se a cobra comeu a fruta ===
def hitFruit(snake, fruit):
    return fruit in snake

# === Verifica se a cabeça colidiu com o corpo ===
def SnakeHitItself(snake):
    head = snake[0]
    body = snake[1:]
    return head in body

# === Verifica se a cobra colidiu com a borda ===
def actorSnakeBorder(snake, window):
    head = snake[0]
    return actorHitBorder(personagem=head, window=window)

# === Evita que a cobra vá na direção oposta imediatamente ===
def directionIsOpossite(currentDirection, direction):
    match direction:
        case curses.KEY_UP:
            return currentDirection == curses.KEY_DOWN
        case curses.KEY_DOWN:
            return currentDirection == curses.KEY_UP
        case curses.KEY_LEFT:
            return currentDirection == curses.KEY_RIGHT
        case curses.KEY_RIGHT:
            return currentDirection == curses.KEY_LEFT

# === Move a cobrinha na direção escolhida ===
def MoveCobra(snake, direction, SnakeAteFruit):
    head = snake[0].copy()  # Copia posição da cabeça
    movePerson(personagem=head, direction=direction)  # Move a nova cabeça
    snake.insert(0, head)  # Adiciona no início da lista
    if not SnakeAteFruit:
        snake.pop()  # Remove a cauda se não comeu fruta

# === Limpa a tela e desenha a borda ===
def ConfiguraAmbiente(window):
    window.clear()
    window.border(0)

# === Desenha a cobra na tela ===
def CreateSnake(snake, window):
    head = snake[0]
    IniciaPersonagem(personagem=head, window=window, char="@")  # Cabeça com "@"
    body = snake[1:]
    for body_parts in body:
        IniciaPersonagem(personagem=body_parts, window=window, char="*")  # Corpo com "*"

# === Desenha qualquer personagem (cobra ou fruta) na tela ===
def IniciaPersonagem(personagem, window, char):
    window.addch(personagem[0], personagem[1], char)

# === Lê a nova direção com timeout ===
def GetNewDirection(window, timeout):
    window.timeout(timeout)
    direction = window.getch()
    if direction in [curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT]:
        return direction
    else:
        return None

# === Atualiza a posição de um personagem com base na direção ===
def movePerson(personagem, direction):
    match direction:
        case curses.KEY_UP:
            personagem[0] -= 1
        case curses.KEY_DOWN:
            personagem[0] += 1
        case curses.KEY_LEFT:
            personagem[1] -= 1
        case curses.KEY_RIGHT:
            personagem[1] += 1

# === Verifica se personagem encostou na borda da tela ===
def actorHitBorder(personagem, window):
    height, width = window.getmaxyx()
    if personagem[0] <= 0 or personagem[0] >= height - 1:
        return True
    if personagem[1] <= 0 or personagem[1] >= width - 1:
        return True
    return False

# === Ponto de entrada do jogo ===
if __name__ == "__main__":
    curses.wrapper(ExibeTela, speedGame=EscolheDificuldade(),desejaAumentarVelocidade=PerguntaSeAumentaVelocidade())  # Inicializa curses e roda o jogo
