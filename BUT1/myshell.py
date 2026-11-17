import os

while True:
    try:
        i = input("myshell>")
        if i.strip() == "quitter":
            break
        args = i.split()
        if not args:
            continue  

        background = False
        if args[-1] == "&":
            background = True
            args = args[:-1]

        try:
            pid = os.fork()
            if pid == 0:
                os.execvp(args[0], args)
            else:   
                if not background:
                    pid_retour, status = os.waitpid(pid, 0)
                    print(f"PID: {pid_retour}, Code retour: {os.WEXITSTATUS(status)}")

        except OSError as e:
            print(f"Erreur: {e.strerror}")

    except KeyboardInterrupt:
        print("")
        print("Veuillez écrire 'quitter' pour fermer le mini shell")
        continue