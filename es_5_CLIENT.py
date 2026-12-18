import socket
from pynput import keyboard

IP = '192.168.0.202'
PORTA = 12000
TASTI = ("W", "A", "S", "D", "+", "-")
TASTO_USCITA_PROGRAMMA = "X"
BUFFER = 1024

def premiTasti(premuti, s):
    print("> comincia a muoverti!")
    while True:
        def on_press(key):
            c = getattr(key, "char", None)
            if c is None:
                return
            c = c.upper()
            if c in TASTI and c not in premuti:
                premuti.add(c)
                s.sendall(c.encode())
            elif c == TASTO_USCITA_PROGRAMMA:
                s.sendall(c.encode())
                return False

        def on_release(key):
            c = getattr(key, "char", None)
            if c is None:
                return
            c = c.upper()
            if c in premuti:
                premuti.discard(c)
                if c in ("W", "A", "S", "D"):
                    s.sendall("P".encode())

        with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
            listener.join()
        break

def main():
    s = socket.create_connection((IP, PORTA))
    premuti = set()

    premiTasti(premuti, s)

    s.close()    

if __name__ == "__main__":
    main()