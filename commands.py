import os
import subprocess
import shutil
import sys
import stat
import datetime

def exit():
    return False

def echo(args=[]):
    string = " ".join(arg for arg in args if not arg.startswith("--"))
    print(string)
    return True

def cd(args=[], sd="C:/", cwd="C:/"):
    if not args:
        return True, cwd

    target = " ".join(args)

    if target.startswith("~"):
        subpath = target[1:].lstrip("/\\")
        if subpath:
            new_path = os.path.normpath(os.path.join(sd, subpath))
        else:
            new_path = sd
    elif target == "..":
        if os.path.abspath(cwd) == os.path.abspath(sd):
            return True, cwd
        new_path = os.path.dirname(cwd.rstrip("/"))
    elif os.path.isabs(target):
        new_path = os.path.normpath(target)
    else:
        new_path = os.path.normpath(os.path.join(cwd, target))

    new_path = new_path.replace("\\", "/")

    if os.path.isdir(new_path):
        return True, new_path
    else:
        print(f"The system cannot find the path specified: {target}")
        return True, cwd

def ls(cwd="C:/", args=[]):
    show_all = any(flag in args for flag in ["-a", "-al", "-la"])
    long_format = any(flag in args for flag in ["-l", "-al", "-la"])
    sort_time = "-t" in args
    sort_size = "-S" in args

    try:
        entries = os.listdir(cwd)
        entries_data = []

        for entry in entries:
            if not show_all and entry.startswith("."):
                continue

            full_path = os.path.join(cwd, entry)
            try:
                st = os.stat(full_path)
                entries_data.append((entry, full_path, st))
            except Exception:
                continue

        if sort_time:
            entries_data.sort(key=lambda e: e[2].st_mtime, reverse=True)
        elif sort_size:
            entries_data.sort(key=lambda e: e[2].st_size, reverse=True)
        else:
            entries_data.sort(key=lambda e: e[0].lower())

        for entry, full_path, st in entries_data:
            if long_format:
                size = st.st_size
                mtime = datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M")
                perms = _get_permissions(st)
                kind = "d" if os.path.isdir(full_path) else "-"
                print(f"{kind}{perms} {size:>10} {mtime} {entry}")
            else:
                if os.path.isdir(full_path):
                    print(f"[DIR]  {entry}")
                else:
                    print(f"       {entry}")

    except Exception as e:
        print(f"Error listing directory: {e}")
    return True

def _get_permissions(st):
    perms = ""
    for who in (stat.S_IRUSR, stat.S_IWUSR, stat.S_IXUSR,
                stat.S_IRGRP, stat.S_IWGRP, stat.S_IXGRP,
                stat.S_IROTH, stat.S_IWOTH, stat.S_IXOTH):
        perms += _perm_char(st.st_mode, who)
    return perms

def _perm_char(mode, flag):
    if mode & flag:
        if flag in (stat.S_IXUSR, stat.S_IXGRP, stat.S_IXOTH):
            return "x"
        elif flag in (stat.S_IWUSR, stat.S_IWGRP, stat.S_IWOTH):
            return "w"
        else:
            return "r"
    return "-"

def mkdir(args=[], cwd="C:/"):
    if not args:
        print("mkdir: missing folder name")
        return True
    folder_name = " ".join(args)
    path = os.path.join(cwd, folder_name)
    try:
        os.makedirs(path, exist_ok=False)
        print(f"Directory created: {folder_name}")
    except FileExistsError:
        print(f"mkdir: cannot create directory '{folder_name}': already exists")
    except Exception as e:
        print(f"mkdir: {e}")
    return True

def rmdir(args=[], cwd="C:/"):
    if not args:
        print("rmdir: missing folder name")
        return True

    recursive = False
    if "-r" in args:
        recursive = True
        args.remove("-r")

    folder_name = " ".join(args)
    path = os.path.join(cwd, folder_name)

    try:
        if recursive:
            shutil.rmtree(path)
            print(f"Directory removed recursively: {folder_name}")
        else:
            os.rmdir(path)
            print(f"Directory removed: {folder_name}")
    except FileNotFoundError:
        print(f"rmdir: cannot remove '{folder_name}': No such directory")
    except OSError:
        print(f"rmdir: cannot remove '{folder_name}': Directory not empty (use -r to force)")
    except Exception as e:
        print(f"rmdir: {e}")
    return True

def edit(args=[], cwd="C:/"):
    if not args:
        print("edit: missing filename")
        return True
    filename = " ".join(args)
    path = os.path.join(cwd, filename)
    path = os.path.normpath(path)

    try:
        subprocess.Popen(["notepad.exe", path])
    except FileNotFoundError:
        print("edit: notepad.exe not found")
    except Exception as e:
        print(f"edit: {e}")
    return True

def open_explorer(cwd="C:/"):
    cwd = os.path.abspath(cwd)
    cwd = os.path.normpath(cwd)

    try:
        if sys.platform.startswith("win"):
            subprocess.Popen(["explorer", cwd])
        elif sys.platform.startswith("linux"):
            subprocess.Popen(["xdg-open", cwd])
        elif sys.platform == "darwin":
            subprocess.Popen(["open", cwd])
        else:
            print("open: unsupported platform")
    except Exception as e:
        print(f"open: {e}")
    return True

def clear():
    try:
        if sys.platform.startswith("win"):
            os.system("cls")
        else:  # Linux/macOS
            os.system("clear")
    except Exception as e:
        print(f"clear: {e}")
    return True