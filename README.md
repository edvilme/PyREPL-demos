# PyREPL Demos

Planned demos for customizing the PyREPL using `PYTHONSTARTUP`:

1. **Hello World startup file**: Run a `pythonrc.py` file that prints a plain-text welcome message when the REPL starts.
2. **ANSI and ASCII art startup message**: Render an image of the Seattle skyline as colorful ANSI terminal art, with a plain ASCII version for comparison.
3. **Custom prompts**: Replace the primary and continuation prompts using `sys.ps1` and `sys.ps2`.
4. **Animated startup message**: Show an animation when the REPL starts.
5. **Talking cow**: Use `sys.displayhook` and cowsay to display expression results.
6. **Command execution time**: Use `statement_submitted_hook` and `sys.ps1` to show how long statements take to execute.
7. **Presentation mode**: Broadcast a presentation-friendly view of the PyREPL to the audience.
8. **Syntax tree**: Visualize the AST of submitted statements using `statement_submitted_hook`.
9. **Error assist**: Use `sys.excepthook` and a local LLM to explain exceptions and suggest fixes.
10. **Fortune-teller robot**: Connect a local LLM and an Arduino to `statement_submitted_hook` to predict the result of submitted code.

The proposed [`statement_submitted_hook`](https://github.com/python/cpython/pull/157241) was still under review when the talk outline was written.