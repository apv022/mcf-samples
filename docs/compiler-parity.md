# Compiler compatibility

The seven courses were previously validated and compiled successfully with both `mcf-npm` and `mcf-python`.

The repository scripts make that check repeatable:

```bash
scripts/validate_all.sh
scripts/compile_all.sh
```

After changing course content or assets, rerun both commands and inspect the generated libraries in a browser.

| Course | mcf-npm | mcf-python |
| --- | --- | --- |
| minimal | validates and compiles | validates and compiles |
| showcase | validates and compiles | validates and compiles |
| calculus-i | validates and compiles | validates and compiles |
| basic-arithmetic | validates and compiles | validates and compiles |
| edgar-allan-poe | validates and compiles | validates and compiles |
| ancient-egypt | validates and compiles | validates and compiles |
| history-of-computer-science | validates and compiles | validates and compiles |

The compilers may generate different HTML and math markup. Compatibility means that they preserve the same MCF course structure, activities, questions, and local assets—not that their output is byte-identical.

Theoria compatibility should be tested by importing each course ZIP at https://theoria-core.vercel.app/.
