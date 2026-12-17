# FocusLedger

Merge overlapping study intervals and identify the longest uninterrupted break.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

All times are minutes within the given window. Sessions extending beyond it are clipped.

## Example input

```json
{
  "window": [
    480,
    900
  ],
  "sessions": [
    [
      500,
      560
    ],
    [
      540,
      600
    ],
    [
      720,
      850
    ]
  ]
}
```

## Example result

```json
{
  "merged": [
    [
      500,
      600
    ],
    [
      720,
      850
    ]
  ],
  "focused": 230,
  "longest_break": [
    600,
    720
  ]
}
```

## Reference check

The built-in test evaluates `output["focused"] == 230 and output["longest_break"] == [600,720]` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
