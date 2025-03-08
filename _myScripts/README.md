# How-To from Oliver Dieterle

## Execute the scripts from the virtual environment:**

1) In VSCode Powershell console run
`./_myScripts/_activate_virtual_env.ps1`
2) By pressing `F5` the actually opened Python file can be debugged.
3) To exit the virtual env run `./_myScripts/_deactivate_virtual_env.ps1`

## Install packages:

### For global Python installation in C:/Python39/python.exe

In powershell console:
* Deactivate virtual environment if active 
* py -m pip install xxx 

### Inside virtual environment:

In powershell console:
* Activate virtual environment
* pip install xxx

## launch.json

It was already setupin launch.json, that the python.exe from the virtual env is used:

```vscode
"configurations": [
        {
            "name": "Python (venv) Debugger: Current File",
            "type": "debugpy",
            "request": "launch",
            "program": "${file}",
            "console": "integratedTerminal",
            "python": "${workspaceFolder}\\venv\\Scripts\\python.exe",
            "env": {
                "PYTHONPATH": "${workspaceFolder}"
            }
        }
    ]