# A simple 4-instruction Virtual Machine
class VirtualMachine:
    def __init__(self, program):
        self.registers = [0] * 4  # 4 Registers: R0, R1, R2, R3
        self.pc = 0               # Program Counter
        self.program = program    # The "Memory" containing instructions

    def run(self):
        while self.pc < len(self.program):
            instruction = self.program[self.pc]
            opcode = instruction[0]
            
            if opcode == "LOAD":     # LOAD value into Register
                _, reg_idx, val = instruction
                self.registers[reg_idx] = val
            elif opcode == "ADD":    # ADD R1 + R2 and store in R0
                _, r_dest, r1, r2 = instruction
                self.registers[r_dest] = self.registers[r1] + self.registers[r2]
            elif opcode == "PRINT":  # Output Register value
                _, reg_idx = instruction
                print(f"Register {reg_idx}: {self.registers[reg_idx]}")
            elif opcode == "HALT":
                break
                
            self.pc += 1

# Example "Machine Code" to add 5 + 10
code = [
    ("LOAD", 1, 5),   # Load 5 into R1
    ("LOAD", 2, 10),  # Load 10 into R2
    ("ADD", 0, 1, 2), # Add R1 + R2, store in R0
    ("PRINT", 0),     # Print R0
    ("HALT",)
]

vm = VirtualMachine(code)
vm.run()
