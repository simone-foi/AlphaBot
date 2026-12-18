import socket
import libreria

alphabot = libreria.AlphaBot()

BUFFER = 1024

COMANDI = {
    "W": alphabot.forward,
    "S": alphabot.backward,
    "A": alphabot.left,
    "D": alphabot.right,
    "P": alphabot.stop,
    "+": alphabot.increase_speed,
    "-": alphabot.decrease_speed
}

def movimenti(conn):
    conn.settimeout(0.05)
    ultimo = "P"
    while True:
        try:
            dati = conn.recv(BUFFER).decode()
        except socket.timeout:
            if alphabot.sensoriOK() and ultimo in ("S"):
                COMANDI["P"]()
                ultimo = "P"
            continue
        if not dati:
            return
        for c in dati.upper():
            if alphabot.sensoriOK() and c in ("S"):
                COMANDI["P"]()
                ultimo = "P"
                continue
            elif c in COMANDI:
                COMANDI[c]()
                if c in ("W", "A", "S", "D", "P"):
                    ultimo = c

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", 12000))
    server.listen(1)
    print("server avviato...")
    try:
        conn, indirizzo = server.accept()
        print("client collegato...")

        movimenti(conn)

        conn.close()
    finally:
        alphabot.stop()
        alphabot.cleanup()
        server.close()

if __name__ == "__main__":
    main()