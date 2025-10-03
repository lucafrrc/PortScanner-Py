import socket

def main():
    titulo = "SCANNER PORT - by Luca"
    print(f"\033[4;34m{titulo:^50}\033[0m")
    
    ip, porta = input("Escreva o IP e a porta: ").split()
    porta = int(porta)
    
    testar_porta(ip, porta)

def testar_porta(ip, porta):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    try:
        resultado = sock.connect_ex((ip, porta))

        if resultado == 0:
            print(f"✅ A Porta {porta} esta - ABERTA")
        else: 
            print(f"❌ A Porta {porta} esta - FECHADA")

    except socket.timeout:
        print(f"⏰ Porta {porta} - TIMEOUT (possivelmente filtrada)")
    except Exception as e:
        print(f"💥 Porta {porta} - ERRO: {e}")
    finally:
        sock.close()

if __name__ == "__main__":
    main()