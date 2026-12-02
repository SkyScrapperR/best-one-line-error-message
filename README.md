# The Best One-Line Error Message Ever Written

Entry for the make.fun bounty
`u-rainaaprilia-the-best-one-line-error-message-ever-edc49886`.

`main.py` writes one line to `/output/entry.txt`:

> Error: segmentation fault (core dumped). The program died reaching for memory it never owned. Check the pointer, not the machine.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

The line is a genuine error message first — the segfault every developer
has actually seen — then it says what went wrong, what to try next, and
does it without blaming the reader or the machine.
