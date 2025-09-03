# PyShell

A lightweight, cross-platform Python shell inspired by Windows CMD and Linux Bash. Designed for learning, experimentation, and fun, PyShell supports basic shell commands, file manipulation, and more. Future plans include an integrated text editor and advanced shell features.

![Python version](https://img.shields.io/badge/Python-3.12%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)

## 🛠 Installation

To install PyShell, follow these steps:

1. Clone the repository:
   ```bash
   git clone https://github.com/eBottura29/PyShell
   ```
2. Navigate into the cloned directory:
   ```bash
   cd minishell
   ```

## 🚀 Features

- Cross-platform: Works on Windows, Linux, and macOS.

- Basic shell commands:
  - `cd` – change directories, supports `..` and `~`
  - `ls` – list files and directories with optional flags `(-a, -l, -t, -S)`
  - `mkdir` / `rmdir` – create and remove directories (`rmdir -r` for recursive delete)
  - `echo` – print text to the shell
  - `edit` – open files in Notepad (or system default editor)
  - `open` – open the current directory in the system's file explorer
  - `clear` / `cls` – clear the terminal screen
  - `exit` – exit the shell

- Case-insensitive commands – works with uppercase, lowercase, or mixed commands.

- Supports spaces in file/folder names – e.g., `cd "Program Files"`

- Advanced `ls` sorting – sort by size `(-S)` or modification time `(-t)`

- Recursive directory removal – `rmdir -r FolderName`

## Contributing

We welcome contributions! To contribute to PyShell, please fork the repository and submit a pull request. You can also open issues for any bugs or enhancements.

## License

This project is licensed under the MIT License.