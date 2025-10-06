# dice-roll

A lightweight CLI dice roller for tabletop RPG gaming. Roll d4, d6, d8, d10, d12, d20, and d100 dice with support for multiple dice and modifiers.

## Usage

```bash
python3 dice.py d20              # Roll a single d20
python3 dice.py 2d6              # Roll 2d6 and sum
python3 dice.py 3d8+5            # Roll 3d8, add 5
python3 dice.py d100-10          # Roll d100, subtract 10
python3 dice.py 4d6 -v           # Verbose mode shows individual rolls
```

## Installation

```bash
chmod +x dice.py
./dice.py d20
```

## Features

- Standard RPG dice: d4, d6, d8, d10, d12, d20, d100
- Multiple dice notation (e.g., 3d6)
- Modifiers (+/- any number)
- Verbose mode to see individual rolls
- Zero dependencies

## Examples

```bash
$ python3 dice.py d20
15

$ python3 dice.py 2d6+3
11

$ python3 dice.py 4d6 -v
🎲 Rolling 4d6
   Individual rolls: [4, 6, 2, 5]
   Total: 17
```
