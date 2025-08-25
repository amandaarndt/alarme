
import datetime
import time
import winsound

def validar_horario(horario):
    try:
        datetime.datetime.strptime(horario, "%H:%M")
        return True
    except ValueError:
        return False

def definir_alarme():
    while True:
        horario = input("Defina o horário do alarme (HH:MM): ")
        if validar_horario(horario):
            return horario
        else:
            print("Formato inválido. Tente novamente.")

def tocar_alarme():
    print("\n⏰ Time to wake up!")
    for _ in range(3):
        winsound.Beep(2500, 1000)
        time.sleep(0.5)

def main():
    alarm_time = definir_alarme()
    print("Alarme definido para", alarm_time)
    try:
        while True:
            now = datetime.datetime.now().strftime("%H:%M")
            print("Agora:", now, end="\r")
            if now == alarm_time:
                tocar_alarme()
                break
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nPrograma encerrado pelo usuário.")

if __name__ == "__main__":
    main()
