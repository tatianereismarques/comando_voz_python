import speech_recognition as sr
import os
import subprocess

# Função para ouvir e reconhecer fala:
def ouvir_microfone():
    microfone = sr.Recognizer()

    with sr.Microphone() as source:
        # Redução de ruídos
        microfone.adjust_for_ambient_noise(source)
        print("O que você deseja fazer?")
        audio = microfone.listen(source)

    try:
        frase = microfone.recognize_google(audio, language="pt-BR")

        if "navegador" in frase:
            os.startfile("start chrome.exe")
            return False
        elif "Excel" in frase:
            os.startfile("start excel.exe")
            return False
        elif "PowerPoint" in frase:
            os.startfile("start POWERPOINT.exe")
            return False
        elif "Edge" in frase:
            os.startfile("start msedge.exe")
        elif "Fechar" in frase:
            os.startfile("exit")
            return True

        # Retornando frase pronunciada
        print("Você gostaria de: " + frase)

        # Reconhecimento com falha
    except sr.UnknownValueError:
        print("Não entendi o que você disse.")

    return False

while True:
    if ouvir_microfone():
        break
