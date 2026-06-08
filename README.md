# Brook
A basic programming language inspired loosely by [Piet (2008)](https://www.dangermouse.net/esoteric/piet.html). Very basic and functions based on a stack and program counter.

A program is a 16x16 PNG image, where each pixel represents a different command based on its colour.

You can push numbers 0-15 to the stack (or input your own), perform arithmetic on these values and output them as integers or their ASCII symbol.

The language also supports basic stack manipulation and control flow for simple loops, but those with a more intelligent mind than me might find that while simple, this language could be capable of a lot.

## Installation
Enter the following into the command terminal:

`pip install git+https://github.com/jack-bbnk/brook-lang.git`

## Usage
To run a program, open the command terminal and enter `brook </directory/filename.png>`



### Special Characters

| Colour | Instruction | RGB | Effect |
|:------:|:------------|:----|:-------|
| ![](https://placehold.co/20x20/FFFFFF/FFFFFF.png) | `NOP` | `(255, 255, 255)` | Do nothing (whitespace) |
| ![](https://placehold.co/20x20/000000/000000.png) | `HALT` | `(0, 0, 0)` | Stop execution |

### Numbers — Pushing Values to Stack

| Colour | Instruction | RGB | Effect |
|:------:|:------------|:----|:-------|
| ![](https://placehold.co/20x20/b42828/b42828.png) | `PUSH_0` | `(180, 40, 40)` | Pushes 0 onto the stack |
| ![](https://placehold.co/20x20/DC5A1E/DC5A1E.png) | `PUSH_1` | `(220, 90, 30)` | Pushes 1 onto the stack |
| ![](https://placehold.co/20x20/F09B19/F09B19.png) | `PUSH_2` | `(240, 155, 25)` | Pushes 2 onto the stack |
| ![](https://placehold.co/20x20/D2D228/D2D228.png) | `PUSH_3` | `(210, 210, 40)` | Pushes 3 onto the stack |
| ![](https://placehold.co/20x20/5AC432/5AC432.png) | `PUSH_4` | `(90, 196, 50)` | Pushes 4 onto the stack |
| ![](https://placehold.co/20x20/1EB482/1EB482.png) | `PUSH_5` | `(30, 180, 130)` | Pushes 5 onto the stack |
| ![](https://placehold.co/20x20/1E9BDC/1E9BDC.png) | `PUSH_6` | `(30, 155, 220)` | Pushes 6 onto the stack |
| ![](https://placehold.co/20x20/374BD7/374BD7.png) | `PUSH_7` | `(55, 75, 215)` | Pushes 7 onto the stack |
| ![](https://placehold.co/20x20/7D2DD7/7D2DD7.png) | `PUSH_8` | `(125, 45, 215)` | Pushes 8 onto the stack |
| ![](https://placehold.co/20x20/CD2DAA/CD2DAA.png) | `PUSH_9` | `(205, 45, 170)` | Pushes 9 onto the stack |
| ![](https://placehold.co/20x20/8C503C/8C503C.png) | `PUSH_10` | `(140, 80, 60)` | Pushes 10 onto the stack |
| ![](https://placehold.co/20x20/647850/647850.png) | `PUSH_11` | `(100, 120, 80)` | Pushes 11 onto the stack |
| ![](https://placehold.co/20x20/3C6478/3C6478.png) | `PUSH_12` | `(60, 100, 120)` | Pushes 12 onto the stack |
| ![](https://placehold.co/20x20/785064/785064.png) | `PUSH_13` | `(120, 80, 100)` | Pushes 13 onto the stack |
| ![](https://placehold.co/20x20/507864/507864.png) | `PUSH_14` | `(80, 120, 100)` | Pushes 14 onto the stack |
| ![](https://placehold.co/20x20/645078/645078.png) | `PUSH_15` | `(100, 80, 120)` | Pushes 15 onto the stack |

### Arithmetic Operations

| Colour | Instruction | RGB | Effect |
|:------:|:------------|:----|:-------|
| ![](https://placehold.co/20x20/00C8C8/00C8C8.png) | `ADD` | `(0, 200, 200)` | Push a + b |
| ![](https://placehold.co/20x20/1E82BE/1E82BE.png) | `SUB` | `(30, 130, 190)` | Push a - b |
| ![](https://placehold.co/20x20/3228AA/3228AA.png) | `MUL` | `(50, 40, 170)` | Push a * b |
| ![](https://placehold.co/20x20/8C19A5/8C19A5.png) | `DIV` | `(140, 25, 165)` | Push a ÷ b (integer) |
| ![](https://placehold.co/20x20/AA1950/AA1950.png) | `MOD` | `(170, 25, 80)` | Push a mod b |

### Stack Manipulation

| Colour | Instruction | RGB | Effect |
|:------:|:------------|:----|:-------|
| ![](https://placehold.co/20x20/FFD75A/FFD75A.png) | `DUP` | `(255, 215, 90)` | Duplicate top of stack |
| ![](https://placehold.co/20x20/AF9B46/AF9B46.png) | `SWAP` | `(175, 155, 70)` | Swap top two items |
| ![](https://placehold.co/20x20/735F37/735F37.png) | `POP` | `(115, 95, 55)` | Disregard top of stack |

### Input / Output

| Colour | Instruction | RGB | Effect |
|:------:|:------------|:----|:-------|
| ![](https://placehold.co/20x20/FFFF64/FFFF64.png) | `PRINT_NUM` | `(255, 255, 100)` | Pop & print as number |
| ![](https://placehold.co/20x20/FFC364/FFC364.png) | `PRINT_CHAR` | `(255, 195, 100)` | Pop & print as ASCII character |
| ![](https://placehold.co/20x20/96FF78/96FF78.png) | `INPUT` | `(150, 255, 120)` | Read int, push on to stack |

### Comparison

| Colour | Instruction | RGB | Effect |
|:------:|:------------|:----|:-------|
| ![](https://placehold.co/20x20/FF82FF/FF82FF.png) | `EQ` | `(255, 130, 175)` | Push 1 if a == b, push 0 otherwise |
| ![](https://placehold.co/20x20/B982FF/B982FF.png) | `LT` | `(185, 130, 255)` | Push 1 if a < b, push 0 otherwise |
| ![](https://placehold.co/20x20/82C3FF/82C3FF.png) | `GT` | `(130, 195, 255)` | Push 1 if a > b, push 0 otherwise |

### Control Flow

| Colour | Instruction | RGB | Effect |
|:------:|:------------|:----|:-------|
| ![](https://placehold.co/20x20/371950/371950.png) | `JUMP_ROW` | `(55, 25, 80)` | Unconditional jump to row N (next pixel must be a PUSH referring to which row to jump to) |
| ![](https://placehold.co/20x20/193750/193750.png) | `JUMP_IF_ZERO` | `(25, 55, 80)` | Jump to row N if top == 0, pop (next pixel must be a PUSH referring to which row to jump to) |
| ![](https://placehold.co/20x20/501919/501919.png) | `JUMP_IF_NONZERO` | `(80, 25, 25)` | Jump to row N if top != 0, pop (next pixel must be a PUSH referring to which row to jump to)  |

## Examples
These examples are available in the 'examples' folder.

### Hello World
This code simply outputs "Hello World" to the console.

![Hello World](images/readme_hello_world_light.png#gh-light-mode-only)
![Hello World Dark](images/readme_hello_world.png#gh-dark-mode-only)

### Euclidian Greatest Common Divisor
This program ouputs the greatest common divisor of two integer inputs.

![GCD](images/readme_gcd_light.png#gh-light-mode-only)
![GCD Dark](images/readme_gcd.png#gh-dark-mode-only)