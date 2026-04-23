import datatime

USERNAME = "admin"
PASSWORD = "1234"

MAX_ATTEMPTS = 3

def log_attempt(username, status):
    with open("login_log.txt", "a") as log:
        time = datatime.datetime.now()
        log.write(f"{time} - User: {username} - {status}\n")

def login():
    attempts = 0

    while attempts < MAX_ATTEMPTS:
        user_input = input("Usuário: ")
        pass_input = input("Senha: ")

        if user_input == USERNAME and pass_input == PASSWORD:
            print("✅ Acesso permitido")
            log_attempt(user_input, "SUCCESS")
            return
        else:
            print("❌ Acesso negado")
            log_attempt(user_input, "FAILED")
            attempts += 1

    print("🔒 Conta bloqueada")
