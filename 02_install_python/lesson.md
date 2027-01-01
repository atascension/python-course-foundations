# Install and set up Python

## Definition

Setting up Python means installing the **Python interpreter**, which runs your code, and connecting it to the editor where you write that code. In this class, the editor is **Visual Studio Code (VS Code)**.

## Why It Exists

A Python file contains instructions that need an interpreter to run. VS Code gives you a place to write and edit those instructions. The Python extension connects the editor to the Python installation you choose so VS Code can run your files.

## Anatomy

| Tool | What it does |
| --- | --- |
| **Python interpreter** | Reads the instructions you write in Python and runs them. |
| **Visual Studio Code (VS Code)** | Gives you a place to write, edit, and organize your code. |
| **Python extension** | Adds Python support to VS Code. It helps the editor find a Python interpreter and use it to run your files. |

### What the version check tells you on macOS and Linux

A **terminal** is a window where you type a **command**, an instruction for your computer, and see the result. Type one command at a time and press Enter or Return to run it.

The version check `python3 --version` has two parts separated by a space. `python3` starts the Python 3 interpreter. The second part is the **option** `--version`. The two hyphens and the word `version` tell Python to show its version number and then finish.

A successful check looks like this. The numbers after `3` can differ.

```text
Python 3.14.0
```

[Python documentation · `--version`](https://docs.python.org/3/using/cmdline.html#cmdoption-version)

### What the setup check runs

A **script** is a file that Python can read and run. The ending `.py` identifies a Python file. A **comment** is a note for the person reading a script. Here’s the comment the setup check uses.

```python
# This file checks that Python can open and run a script.
```

The `#` starts the comment. The words after it explain the file’s purpose. Python skips that line, so the script finishes without displaying a message. [Python documentation · Comments](https://docs.python.org/3/reference/lexical_analysis.html#comments)

## Practical Example

### 1. Install Python 3

Follow the steps for your operating system. If you’re in the live class and setup is taking time, you can [continue in a browser](#continue-in-a-browser).

#### Windows

1. Open [Python.org’s Windows downloads page](https://www.python.org/downloads/windows/). Select **Latest Python install manager**, then choose **Download Installer (MSIX)**. The file ending in `.msix` installs the manager that sets up Python for you.
2. Open the downloaded file and select **Install**.
3. Follow the setup prompts. If setup doesn’t open after installation, open **Python install manager** from the Windows **Start** menu. If it asks whether to install **CPython**, type `Y` for yes and press Enter. CPython is the standard Python interpreter we use in this class.
4. When setup finishes, continue to [step 2](#2-install-vs-code). You’ll confirm the Python version in the VS Code interpreter list in [step 3](#3-add-the-python-extension-and-choose-an-interpreter).

[Python documentation · Windows installation](https://docs.python.org/3/using/windows.html#installation)

#### macOS

1. Open the [Python downloads page for macOS](https://www.python.org/downloads/macos/) and choose the latest stable Python 3 release for your macOS version. A stable release is ready for general use. The installer file ends in `.pkg`.
2. Open the downloaded package and follow the installer’s prompts using the default options.
3. In Finder, open **Applications** and then the new **Python 3** folder, which includes the version number in its name. Double-click **Install Certificates.command**. This sets up the information Python uses to verify secure websites when it connects to them.
4. Press Command + Space, type `Terminal`, and open the app. Enter the version check. If you already installed Python from python.org, you can start with this check.

   ```text
   python3 --version
   ```

If the command is unavailable, make sure the package installer finished, then open a new Terminal window and try again. [Python documentation · macOS installation](https://docs.python.org/3/using/mac.html#installation-steps)

#### Linux

Linux comes in different versions called **distributions**. Many already include Python 3. Open your **Terminal** app and check first.

```text
python3 --version
```

If you see a Python 3 version, continue to [step 2](#2-install-vs-code). If Python is missing, use your distribution’s **package manager**, the tool that installs software from that distribution’s software catalog. If you’re unsure which distribution you’re using, look for its name in your system’s **About** settings.

The commands below start with `sudo`, which runs the following command with permission to make system changes. If Terminal asks for your password, type it and press Enter. The characters usually stay hidden while you type.

**Ubuntu, Debian, or Linux Mint.** `apt` is the package manager. `update` refreshes its list of available software, and `install python3` installs the package named `python3`. Run the lines in order.

```text
sudo apt update
sudo apt install python3
```

**Fedora.** `dnf` is the package manager. `install python3` asks it for the package named `python3`.

```text
sudo dnf install python3
```

**Arch Linux.** On an up-to-date system, use the package manager `pacman`. The uppercase option `-S` tells it to install from the software catalog. The Python 3 package is named `python` here.

```text
sudo pacman -S python
```

If your distribution isn’t listed, look up Python 3 in its package manager or installation guide. After the install finishes, run `python3 --version` again and look for a Python 3 version. [Python documentation · Linux](https://docs.python.org/3/using/unix.html#on-linux) · [Ubuntu · APT](https://ubuntu.com/server/docs/how-to/software/package-management/) · [Fedora · Python package](https://packages.fedoraproject.org/pkgs/python3.14/python3/) · [Arch Linux · Pacman](https://man.archlinux.org/man/pacman.8.en)

### 2. Install VS Code

If you already have VS Code, open it and go to step 3. Otherwise, go to the [VS Code download page](https://code.visualstudio.com/Download) and choose your operating system.

- **Windows.** Open the downloaded **User Installer** and follow the prompts.
- **macOS.** Open the download and drag **Visual Studio Code** to **Applications**.
- **Linux.** Follow the [VS Code instructions for your distribution](https://code.visualstudio.com/docs/setup/linux). For example, choose the `.deb` package on Ubuntu or Debian, or the `.rpm` package on Fedora.

Open VS Code when the installation finishes.

### 3. Add the Python extension and choose an interpreter

1. In VS Code, select **Extensions** in the left sidebar. Its icon looks like four blocks.
2. Search for **Python**, choose the extension published by **Microsoft**, and select **Install**.
3. Choose **File → Open Folder** and open the course folder that contains `02_install_python`. VS Code can remember your interpreter choice for the folder you’re working in.
4. Open the **Command Palette**, the search box for actions in VS Code. Press Ctrl + Shift + P on Windows or Linux, or Command + Shift + P on macOS.
5. Search for **Python: Select Interpreter** and choose your Python 3 installation. Look for a version starting with **Python 3** in the list, such as **Python 3.14.0**. This tells VS Code which Python to use when you run a file.

If the interpreter is missing from the list, confirm that the Microsoft Python extension is installed, restart VS Code, and try again. If your computer blocks new software, you can [continue in a browser](#continue-in-a-browser). [Microsoft · Python in VS Code](https://code.visualstudio.com/docs/languages/python)

### 4. Try the setup check

In the **Explorer** file list on the left of VS Code, open `02_install_python` and select [check_setup.py](check_setup.py). Select the **Run Python File** play button near the top right of the editor. The terminal panel opens and shows the command VS Code used to run the file. When the **prompt**, the place where the terminal is ready for your next command, comes back without an error, the file ran as expected. [Microsoft · Run a Python file](https://code.visualstudio.com/docs/python/run#_run-python-code)

### Continue in a browser

If you can’t install locally, open [OneCompiler’s Python editor](https://onecompiler.com/python). Replace the sample in the editor with the comment from the setup check, then choose **Run**. The console says “Program did not output anything!” because Python skipped the comment. Later, when a lesson asks for a typed answer, open the **I/O** tab and put the answer in the **STDIN** box before selecting **Run**. That box passes your answer to the program.

## Common Use Cases

- Install Python and connect VS Code when you want to save and run your own scripts on your computer.
- Check the version or choose an interpreter again after installing Python on a new computer or switching to a different Python installation.
- Use the browser editor when you can’t install software on the computer you’re using in class.

Continue to [Think Like a Programmer](../03_tlp/lesson.md). After that, you’ll write and run your first message in [Hello World](../04_print/lesson.md).
