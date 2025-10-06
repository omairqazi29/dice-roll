#!/usr/bin/env python3
import random
import sys
import argparse

def roll_dice(dice_type, count=1, modifier=0, verbose=False):
    """Roll dice and return results"""
    dice_map = {
        'd4': 4, 'd6': 6, 'd8': 8, 'd10': 10,
        'd12': 12, 'd20': 20, 'd100': 100
    }

    if dice_type not in dice_map:
        print(f"❌ Invalid dice type: {dice_type}")
        print(f"Available: {', '.join(dice_map.keys())}")
        return

    sides = dice_map[dice_type]
    rolls = [random.randint(1, sides) for _ in range(count)]
    total = sum(rolls) + modifier

    # Display results
    if verbose:
        print(f"🎲 Rolling {count}{dice_type}" + (f" +{modifier}" if modifier else ""))
        print(f"   Individual rolls: {rolls}")
        if modifier:
            print(f"   Sum: {sum(rolls)} + {modifier} = {total}")
        else:
            print(f"   Total: {total}")
    else:
        if count == 1 and modifier == 0:
            print(rolls[0])
        else:
            print(total)

def parse_notation(notation):
    """Parse dice notation like 2d20+5 or d6"""
    notation = notation.lower().strip()

    # Handle modifier
    modifier = 0
    if '+' in notation:
        notation, mod = notation.split('+')
        modifier = int(mod)
    elif '-' in notation:
        notation, mod = notation.split('-')
        modifier = -int(mod)

    # Handle count
    if 'd' not in notation:
        print("❌ Invalid format. Use: [count]d<sides>[+/-modifier]")
        print("   Examples: d20, 2d6, 3d8+5, d100-10")
        return None

    parts = notation.split('d')
    count = int(parts[0]) if parts[0] else 1
    dice_type = f"d{parts[1]}"

    return count, dice_type, modifier

def main():
    parser = argparse.ArgumentParser(
        description='🎲 Roll tabletop RPG dice',
        epilog='Examples: dice.py d20 | dice.py 2d6+3 | dice.py 4d8 -v'
    )
    parser.add_argument('notation', help='Dice notation (e.g., d20, 2d6+3, 3d8-2)')
    parser.add_argument('-v', '--verbose', action='store_true',
                       help='Show detailed roll information')

    args = parser.parse_args()

    result = parse_notation(args.notation)
    if result:
        count, dice_type, modifier = result
        roll_dice(dice_type, count, modifier, args.verbose)

if __name__ == '__main__':
    main()
