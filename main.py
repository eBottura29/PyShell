import commands

def main():
    running = True
    home = "~"
    starting_directory = r"C:/"
    cwd = starting_directory

    while running:
        prompt = cwd.replace("C:", home) + "> "
        ipt = input(prompt).strip()

        if not ipt:
            continue

        parts = ipt.split()
        command = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []

        match command:
            case "echo":
                running = commands.echo(args)
            case "cd":
                running, cwd = commands.cd(args, starting_directory, cwd)
            case "ls":
                running = commands.ls(cwd, args)
            case "mkdir":
                running = commands.mkdir(args, cwd)
            case "rmdir":
                running = commands.rmdir(args, cwd)
            case "edit":
                running = commands.edit(args, cwd)
            case "open":
                running = commands.open_explorer(cwd)
            case "clear" | "cls":
                running = commands.clear()
            case "exit":
                running = commands.exit()
            case _:
                print(f"Unknown command: {parts[0]}")

if __name__ == "__main__":
    main()
