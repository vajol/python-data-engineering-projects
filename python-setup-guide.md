# Comprehensive Python Setup Guide

[Home](README.md#introduction)

This guide will walk you through setting up Python, VS Code, and virtual environments on macOS, Windows, and Linux.

## Table of Contents

1. [Installing Python](#installing-python)
   - [macOS](#macos)
   - [Windows](#windows)
   - [Linux](#linux)
2. [Setting up VS Code](#setting-up-vs-code)
3. [Choosing the Right Python in VS Code](#choosing-the-right-python-in-vs-code)
4. [Using Virtual Environments](#using-virtual-environments)
5. [Installing Packages](#installing-packages)
6. [Working Process](#working-process)

## Installing Python

### macOS

1. Open a web browser and go to the official Python website: https://www.python.org/downloads/
2. Click on the "Download Python" button. It should automatically detect that you're using macOS.
3. Once downloaded, open the installer package and follow the installation wizard.
4. During installation, make sure to check the box that says "Add Python to PATH" if you see it.

To verify the installation:

1. Open Terminal (you can find it using Spotlight search)
2. Type `python3 --version` and press Enter. You should see the Python version you just installed.

### Windows

1. Go to https://www.python.org/downloads/
2. Click on the "Download Python" button for Windows.
3. Run the installer. Important: Check the box that says "Add Python to PATH" before clicking "Install Now".
4. Follow the installation wizard to complete the setup.

To verify the installation:

1. Open Command Prompt
2. Type `python --version` and press Enter. You should see the Python version you just installed.

### Linux

Most Linux distributions come with Python pre-installed. To check if you have Python and which version:

1. Open Terminal
2. Type `python3 --version` and press Enter

If Python is not installed or you want a newer version:

For Ubuntu or Debian-based distributions:

1. Open Terminal
2. Update package list: `sudo apt update`
3. Install Python: `sudo apt install python3`

For Fedora:

1. Open Terminal
2. Install Python: `sudo dnf install python3`

For Arch Linux:

1. Open Terminal
2. Install Python: `sudo pacman -S python`

## Setting up VS Code

1. Download and install VS Code from https://code.visualstudio.com/
2. Open VS Code
3. Go to the Extensions view by clicking on the square icon on the left sidebar or pressing:
   - macOS: `Cmd+Shift+X`
   - Windows/Linux: `Ctrl+Shift+X`
4. Search for "Python" and install the official Python extension by Microsoft

## Choosing the Right Python in VS Code

1. Open a new file in VS Code and save it with a .py extension (e.g., "test.py")
2. In the bottom right corner of the VS Code window, you should see a Python version. Click on it.
3. A list of available Python interpreters will appear at the top. Select the one you just installed.

## Using Virtual Environments

Virtual environments allow you to have isolated environments for different projects. Here's how to set one up:

1. Open the Terminal in VS Code (Terminal > New Terminal)
2. Navigate to your project folder using the `cd` command
3. Create a new virtual environment:
   ```
   python3 -m venv venv  # On macOS and Linux
   python -m venv venv   # On Windows
   ```
   Replace "myenv" with whatever name you want for your environment.
4. Activate the virtual environment:

   - macOS/Linux:
     ```
     source venv/bin/activate
     ```
   - Windows:
     ```
     venv\Scripts\activate
     ```
     You should see (venv) at the beginning of your terminal prompt.

5. VS Code should detect the new environment. If not, select it manually as we did in the previous step.

## Installing Packages

With your virtual environment activated:

1. Use pip to install packages. For example:
   ```
   pip install requests
   ```
2. Create a requirements.txt file to keep track of your packages:
   ```
   pip freeze > requirements.txt
   ```

To update requirements.txt after installing new packages:

1. Install new packages:
   ```
   pip install numpy pandas
   ```
2. Update requirements.txt:
   ```
   pip freeze > requirements.txt
   ```

## Working Process

1. For each new project:

   - Create a new folder
   - Open it in VS Code
   - Create and activate a new virtual environment
   - Install necessary packages
   - Start coding!

2. When you're done working:

   - Save your code
   - Update your requirements.txt if you installed new packages
   - Deactivate your virtual environment by typing `deactivate` in the terminal

3. To work on the project again:
   - Open the project folder in VS Code
   - Activate the virtual environment
   - Continue coding

This process will help you keep your projects organized and isolated from each other.

Remember to regularly update your requirements.txt file as you add or remove packages from your project. This ensures that your project remains reproducible across different environments.

[Back To Top](#table-of-contents)
