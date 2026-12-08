# PyREPL Demos

Planned demos for customizing the PyREPL using `PYTHONSTARTUP`:

## Startup messages

1. **Hello World startup file**: Run a `pythonrc.py` file that prints a plain-text welcome message when the REPL starts.
2. **ANSI and ASCII art startup message**: Use [`ascii-magic`](https://pypi.org/project/ascii-magic/) to render an image of the Seattle skyline as colorful ANSI terminal art, with a plain ASCII version for comparison.
3. **Animated startup message**: Use [`rich`](https://pypi.org/project/rich/) to show an animation when the REPL starts.

## Prompts and timing

4. **Custom prompts**: Replace the primary and continuation prompts using `sys.ps1` and `sys.ps2`.
5. **Command execution time**: Use `statement_submitted_hook` and `sys.ps1` to show how long statements take to execute.

## Output and presentation

6. **Talking cow**: Use `sys.displayhook` and [`cowsay`](https://pypi.org/project/cowsay/) to display expression results.
7. **Presentation mode**: Broadcast a presentation-friendly view of the PyREPL to the audience.

## Code analysis and assistance

8. **Syntax tree**: Visualize the AST of submitted statements using `statement_submitted_hook`, either in the terminal with [`rich`](https://pypi.org/project/rich/) or in a `tkinter` window.
9. **Error assist**: Use `sys.excepthook` and a local LLM via [`ollama`](https://github.com/ollama/ollama-python) to explain exceptions and suggest fixes.
10. **Fortune-teller robot**: Connect a local LLM via [`ollama`](https://github.com/ollama/ollama-python) and an Arduino via [`pyserial`](https://pypi.org/project/pyserial/) to `statement_submitted_hook` to predict the result of submitted code.
11. **Variable viewer**: Show the current values of variables in the current scope in a `tkinter` window.

The proposed [`statement_submitted_hook`](https://github.com/python/cpython/pull/157241) was still under review when the talk outline was written.