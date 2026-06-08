import sys
from PIL import Image


# ========================================
# Colour -> Instruction Mapping
# Tuples represent (R, G, B)
# ========================================

COLOUR_MAP = {

    #Special Characters
    (255, 255, 255): "NOP",
    (0, 0, 0): "HALT",

    #Numbers 0-15
    (180, 40, 40): "PUSH_0",
    (220, 90, 30): "PUSH_1",
    (240, 155, 25): "PUSH_2",
    (210, 210, 40): "PUSH_3",
    (90, 196, 50): "PUSH_4",
    (30, 180, 130): "PUSH_5",
    (30, 155, 220): "PUSH_6",
    (55, 75, 215): "PUSH_7",
    (125, 45, 215): "PUSH_8",
    (205, 45, 170): "PUSH_9",
    #10-15 more earthy tones -- mainly used just for loop jumps
    (140, 80, 60): "PUSH_10",
    (100, 120, 80): "PUSH_11",
    (60, 100, 120): "PUSH_12",
    (120, 80, 100): "PUSH_13",
    (80, 120, 100): "PUSH_14",
    (100, 80, 120): "PUSH_15",

    #Arithmetic Operations
    (0, 200, 200): "ADD",
    (30, 130, 190): "SUB",
    (50, 40, 170): "MUL",
    (140, 25, 165): "DIV",
    (170, 25, 80): "MOD",

    #Stack Manipulation
    (255, 215, 90): "DUP",
    (175, 155, 70): "SWAP",
    (115, 95, 55): "POP",

    #Input / Output
    (255, 255, 100): "PRINT_NUM",
    (255, 195, 100): "PRINT_CHAR",
    (150, 255, 120): "INPUT",

    #Comparison
    (255, 130, 175): "EQ",
    (185, 130, 255): "LT",
    (130, 195, 255): "GT",

    #Control Flow
    (55, 25, 80): "JUMP_ROW",
    (25, 55, 80): "JUMP_IF_ZERO",
    (80, 25, 25): "JUMP_IF_NONZERO",

}

#Maps PUSH_0 .. PUSH_15 -> 0..15
PUSH_VALUES = {f"PUSH_{i}": i for i in range(16)}

# ========================================
# Image Loading
# ========================================

def load_program(filename: str) -> list[str]:
    #Open PNG and return list of instruction names (L->R, T->B)
    #Any colour not in COLOUR_MAP is treated as NOP.
    img = Image.open(filename).convert("RGB")
    instructions = []
    for y in range (img.height):
        for x in range (img.width):
            colour = img.getpixel((x, y))
            instruction = COLOUR_MAP.get(colour, "NOP") #defaults to NOP if get fails
            instructions.append(instruction) #adds to the instruction list

    return instructions

# ========================================
# Interpreter (the big beefy bit)
# ========================================

class Interpreter:

    def __init__(self, width: int = 16):
        #Initialise the stack, program counter, width and running state.
        self.stack: list[int] = []
        self.pc: int = 0
        self.width: int = width
        self.running: bool = False


    def run(self, instructions: list[str]) -> None:
        self.running = True
        self.pc = 0

        while self.running and self.pc < len(instructions):
            instr = instructions[self.pc]

            #---Special Instructions---
            if instr == "NOP":
                self.pc += 1
            elif instr == "HALT":
                self.running = False

            #---Numbers (Push Values)
            elif instr in PUSH_VALUES:
                self.stack.append(PUSH_VALUES[instr])
                self.pc += 1

            #---Arithmetic
            elif instr == "ADD":
                b = self._pop()
                a = self._pop()
                self.stack.append(a + b)
                self.pc += 1
            elif instr == "SUB":
                b =self._pop()
                a = self._pop()
                self.stack.append(a - b)
                self.pc += 1
            elif instr == "MUL":
                b = self._pop()
                a = self._pop()
                self.stack.append(a * b)
                self.pc += 1
            elif instr == "DIV":
                b = self._pop()
                a = self._pop()
                self.stack.append(a // b)
                self.pc += 1
            elif instr == "MOD":
                b = self._pop()
                a = self._pop()
                self.stack.append(a % b)
                self.pc += 1

            #---Stack Manipulation---
            elif instr == "DUP":
                self.stack.append(self._peek())
                self.pc += 1
            elif instr == "SWAP":
                b = self._pop()
                a = self._pop()
                self.stack.append(b)
                self.stack.append(a)
                self.pc += 1
            elif instr == "POP":
                self._pop()
                self.pc += 1
            
            #--Input / Output---
            elif instr == "PRINT_NUM":
                print(self._pop())
                self.pc += 1
            elif instr == "PRINT_CHAR":
                print(chr(self._pop()), end="")
                self.pc += 1
            elif instr == "INPUT":
                self.stack.append(int(input()))
                self.pc += 1

            #---Comparison Operations---
            elif instr == "EQ":
                #Push 1 if EQ, Push 0 if !EQ
                b = self._pop()
                a = self._pop()
                self.stack.append(int(a == b))
                self.pc += 1
            elif instr == "LT":
                #Push 1 if LT, Push 0 if !LT
                b = self._pop()
                a = self._pop()
                self.stack.append(int(a < b))
                self.pc += 1
            elif instr == "GT":
                #Push 1 if GT, Push 0 if !GT
                b = self._pop()
                a = self._pop()
                self.stack.append(int(a > b))
                self.pc += 1

            #---Control Flow---
            elif instr == "JUMP_ROW":
                param = instructions[self.pc + 1]
                row = PUSH_VALUES[param]
                self.pc = row * self.width #start of the row
            elif instr == "JUMP_IF_ZERO":
                cond = self._pop()
                if cond == 0:
                    param = instructions[self.pc + 1]
                    row = PUSH_VALUES[param]
                    self.pc = row * self.width
                else:
                    self.pc += 2
            elif instr == "JUMP_IF_NONZERO":
                cond = self._pop()
                if cond != 0:
                    param = instructions[self.pc + 1]
                    row = PUSH_VALUES[param]
                    self.pc = row * self.width
                else:
                    self.pc += 2
            
            else:
                #Unknown command - skip
                self.pc += 1
    
    #---Helpers---

    def _pop(self) -> int:
        #Pop and return the top of the stack
        if not self.stack:
            raise RuntimeError(f"Stack underflow at PC {self.pc}. Don't pop an empty stack, man.")
        
        return self.stack.pop()
    
    def _peek(self) -> int:
        #Return top of stack without removing
        if not self.stack:
            raise RuntimeError(f"Stack underflow at PC {self.pc}. Don't pop an empty stack, man.")
        
        return self.stack[-1]
    

# ========================================
# Entry Point
# ========================================

def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python main.py <program.png>")
        sys.exit(1)
    
    filename = sys.argv[1]

    try:
        instructions = load_program(filename)
    except FileNotFoundError:
        print(f"Error: Could not find file {filename}. Maybe try supply the file properly next time.")
        sys.exit(1)
    except Exception as e:
        print(f"There was some error loading image: {e}")
        sys.exit(1)
    
    interpreter = Interpreter(width=16)

    try:
        interpreter.run(instructions)
    except RuntimeError as e:
        print(f"Runtime error: {e}")
        sys.exit(1)
    


if __name__ == "__main__":
    main()