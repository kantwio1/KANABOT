def usrchce(prmpt, opts):
    print(f"\n{prmpt}")
    for x, opt in enumerate(opts,start=1):
        print(f"{x}.{opt}")

    while True:
        chce = input("> ")
        if chce.isdigit() and 1 <= int(chce) <= len(opts):
            return opts[int(chce) - 1]
        print("Invalid input. Try again. ")
def prntsctn(title):
        print(f"\n===={title.upper()} ====")
def prntlst(itms):
        for itm in itms:
            print(f"- {itm}")