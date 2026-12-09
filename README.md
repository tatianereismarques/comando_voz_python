# Comando por voz Python
Projeto desenvolvido no Bootcamp Santander: Dados com Python e IA, para capturar áudio via microfone, realizar o reconhecimento de fala e acionar comandos locais no Windows a partir de palavras-chave. 

# Tecnologias utilizadas:
- Python (linguagem de programação)
- Bibliotecas e módulos: SpeechRecognition, PyAudio (via `sr.Microphone`), os e subprocess

# Funcionalidades:
- Captura de áudio com ajuste de ruído ambiente.
- Reconhecimento e no idioma Português Brasil. 
- Verifica palavras-chave na frase capturada para inicialização de aplicativos (navegadores, Excel, PowerPoint e Edge) e encerramento de aplicações. 
- Exibe a frase reconhecida e trata falhas de reconhecimento na voz. 

# Como executar o projeto localmente: siga os passos abaixo em seu terminal.
1. Clone o repositório e acesse a pasta do projeto.
2. Instale as dependências SpeechRecognition e PyAudio
3. Execute o script: python comando_por_voz.py

Atenção: recomenda-se utilizar a versão Python 3.12, pois as bibliotecas de áudio podem apresentar limitações e falta de compatibilidade em versões mais recentes.

Desenvolvido por Tatiane Reis Marques. https://github.com/tatianereismarques