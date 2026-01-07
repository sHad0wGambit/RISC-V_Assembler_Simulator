import sys
def sext(imm):
    size=len(imm)
    if imm[0] == '1':
        return '1'*(32-size) + imm
    else:
        return '0'*(32-size) + imm
def int_to_binary(n):
    if n == 0:
        return '0' * 32  
    elif n < 0:
        
        return bin(n & 0xFFFFFFFF)[2:].zfill(32)  
    else:
        return bin(n)[2:].zfill(32)

def twos_complement(binary_str):
    if binary_str[0] == '1':
        inverted = ''.join('1' if bit == '0' else '0' for bit in binary_str)
        return -(int(inverted, 2) + 1)
    else:
        return int(binary_str, 2)
    
def signed_bin(number):
    binary = bin(number & 0xFFFFFFFF) 
    if number < 0:
        binary = '1' * (32 - len(binary)) + binary
    return binary
class PC:
    index = 0
    binary = ""
    next = 0
    nxt = 0
    lst_idx =0
    def __init__(self,s):
        self.binary = s
        self.index = PC.next
        self.nxt = self.index +4
        PC.next+=4
        PC.lst_idx = self.index
    def update_index(self,n,operand):
        self.index = register_storage[operand] + n
class Memory:
    pntr = 0
    memory_locations = { "0x00010000" : 0 , "0x00010004" : 0 , "0x00010008" : 0 , "0x0001000C" : 0 , "0x00010010":0 ,"0x00010014":0,"0x00010018":0,"0x0001001C":0,"0x00010020":0,"0x00010024":0,"0x00010028":0,"0x0001002C":0,"0x00010030":0,"0x00010034":0,"0x00010038":0,"0x0001003C":0,"0x00010040":0,"0x00010044":0,"0x00010048":0,"0x0001004C":0,"0x00010050":0,"0x00010054":0,"0x00010058":0,"0x0001005C":0,"0x00010060":0,"0x00010064":0,"0x00010068":0,"0x0001006C":0,"0x00010070":0,"0x00010074":0,"0x00010078":0,"0x0001007C":0}
    address_specifier = {  0 : "0x00010000" , 1 : "0x00010004" ,2:"0x00010008" ,3 : "0x0001000C"  ,4: "0x00010010" ,5:"0x00010014",6:"0x00010018", 7: "0x0001001C",8:"0x00010020",9 :"0x00010024",10:"0x00010028",11:"0x0001002C",12:"0x00010030",13:"0x00010034",14:"0x00010038",15:"0x0001003C",16:"0x00010040",17:"0x00010044",18:"0x00010048",19:"0x0001004C",20:"0x00010050",21:"0x00010054",22:"0x00010058",23:"0x0001005C",24:"0x00010060",25:"0x00010064",26:"0x00010068",27:"0x0001006C",28:"0x00010070",29:"0x00010074",30:"0x00010078",31:"0x0001007C"}
    def __init__(self):
        self.pntr = 0
    def store(self,value):
        self.memory_locations[self.address_specifier[self.pntr]] = value
        self.pntr+=1
    def load(self):
        return self.memory_locations[self.address_specifier[self.pntr]]
def add(PC):
    rs1 = reversed_Register_enco[PC.binary[12:17].strip()]
    rs2 = reversed_Register_enco[PC.binary[7:12].strip()]
    rd = reversed_Register_enco[PC.binary[20:25].strip()]
    register_storage[rd] = register_storage[rs1] + register_storage[rs2]

def sub(PC):
    rd = reversed_Register_enco[PC.binary[20:25].strip()]
    rs1 = reversed_Register_enco[PC.binary[12:17].strip()]
    rs2 = reversed_Register_enco[PC.binary[7:12].strip()]
    register_storage[rd] = register_storage[rs1] - register_storage[rs2]

def slt(PC):
    rd = reversed_Register_enco[PC.binary[20:25].strip()]
    rs1 = reversed_Register_enco[PC.binary[12:17].strip()]
    rs2 = reversed_Register_enco[PC.binary[7:12].strip()]
    register_storage[rd] = 1 if register_storage[rs1] < register_storage[rs2] else 0

def srl(PC):
    rd = reversed_Register_enco[PC.binary[20:25].strip()]
    rs1 = reversed_Register_enco[PC.binary[12:17].strip()]
    rs2 = reversed_Register_enco[PC.binary[7:12].strip()]
    shift_amount = register_storage[rs2] & 0x1F  # Only use lower 5 bits
    register_storage[rd] = (register_storage[rs1] & 0xFFFFFFFF) >> shift_amount

def orr(PC):
    rd = reversed_Register_enco[PC.binary[20:25].strip()]
    rs1 = reversed_Register_enco[PC.binary[12:17].strip()]
    rs2 = reversed_Register_enco[PC.binary[7:12].strip()]
    register_storage[rd] = register_storage[rs1] | register_storage[rs2]

def andd(PC):
    rd = reversed_Register_enco[PC.binary[20:25].strip()]
    rs1 = reversed_Register_enco[PC.binary[12:17].strip()]
    rs2 = reversed_Register_enco[PC.binary[7:12].strip()]
    register_storage[rd] = register_storage[rs1] & register_storage[rs2]

def jalr(PC):
    rd = reversed_Register_enco[PC.binary[-12:-7]]
    rs1 = reversed_Register_enco[PC.binary[12:17]]
    imm = twos_complement(PC.binary[0:12])  # Use sign extension via twos_complement
    print(f"jalr : ",imm)
    register_storage[rd] = PC.index + 4
    print(register_storage[rd])
    PC.nxt = (register_storage[rs1] + imm) & 0xFFFFFFFE  # Only clear LSB of final PC value

def jal(PC):
    rd = reversed_Register_enco[PC.binary[-12:-7]]
    imm = twos_complement(PC.binary[12:20] + PC.binary[11] + PC.binary[1:11] + '0')
    register_storage[rd] = PC.index + 4
    PC.nxt = PC.index + imm

def rst():
    for reg in register_storage:
        register_storage[reg] = 0

def addi(PC):
    destination = reversed_Register_enco[PC.binary[-12:-7].strip()]
    operand1 = reversed_Register_enco[PC.binary[-20:-15].strip()]
    imm = PC.binary[0:12].strip()
    register_storage[destination] = register_storage[operand1] + twos_complement(imm)  

def lw(PC):
    destination = reversed_Register_enco[PC.binary[-12:-7]]
    operand1 = reversed_Register_enco[PC.binary[-20:-15]]
    imm = twos_complement(PC.binary[0:12])
    print(f"lw : ",imm)
    memory_int = register_storage[operand1] + imm
    # Map the memory address by adding 0x10000 if it's not already in our range
    if memory_int >= 0x10000:
        memory_int = memory_int - 0x10000
    addr = f"0x{(memory_int + 0x10000):08X}"
    if addr in Memory.memory_locations:
        register_storage[destination] = Memory.memory_locations[addr]
    else:
        print(f"Memory access error: address {hex(memory_int)} not found")

def sw(PC):
    imm = sext(PC.binary[0:7] + PC.binary[20:25])
    imm = int(imm, 2)
    print(f"sw : ",imm)
    rs1 = reversed_Register_enco[PC.binary[12:17]]
    rs2 = reversed_Register_enco[PC.binary[7:12]]
    memory_int = register_storage[rs1] + imm
    # Map the memory address by adding 0x10000 if it's not already in our range
    if memory_int >= 0x10000:
        memory_int = memory_int - 0x10000
    addr = f"0x{(memory_int + 0x10000):08X}"
    if addr in Memory.memory_locations:
        Memory.memory_locations[addr] = register_storage[rs2]
    else:
        print(f"Memory access error: address {hex(memory_int)} not found")

def bne(PC):
    string_imm = PC.binary[-8] + PC.binary[1:7] + PC.binary[-12:-8] + '0'
    imm = twos_complement(string_imm)
    rs2 = reversed_Register_enco[PC.binary[7:12].strip()]
    rs1 = reversed_Register_enco[PC.binary[12:17].strip()]
    if register_storage[rs1] != register_storage[rs2]:
        PC.nxt = PC.index + imm
    else:
        PC.nxt = PC.index + 4

def beq(PC):
    string_imm = PC.binary[-8] + PC.binary[1:7] + PC.binary[-12:-8] + '0'
    imm = twos_complement(string_imm)
    rs2 = reversed_Register_enco[PC.binary[7:12].strip()]
    rs1 = reversed_Register_enco[PC.binary[12:17].strip()]
    if register_storage[rs1] == register_storage[rs2]:
        PC.nxt = PC.index + imm
    else:
        PC.nxt = PC.index + 4

def Op_R(PC):
    if PC.binary[-7:].strip() == "0110011":
        funct3 = PC.binary[-15:-12].strip()
        funct7 = PC.binary[0:7]
        if funct3 == "000":
            if funct7 == "0000000":
                add(PC)
            elif funct7 == "0100000":
                sub(PC)
        elif funct3 == "010":
            slt(PC)
        elif funct3 == "101":
            srl(PC)
        elif funct3 == "110":
            orr(PC)
        elif funct3 == "111":
            andd(PC)
        else:
            print("Invalid Instruction")
    else:
        print("Invalid Instruction")

def Op_I(PC):
    if PC.binary[-7:].strip() == "0000011":
        lw(PC)
    elif PC.binary[-7:].strip() == "0010011" and PC.binary[-15:-12].strip() == "000":
        addi(PC)
    elif PC.binary[-7:].strip() == "1100111":
        jalr(PC)
    else:
        print("Invalid Instruction")

def Op_S(PC):
    if PC.binary[-7:].strip() == "0100011":
        sw(PC)
    else:
        print("Invalid Instruction")

def Op_B(PC):
    if PC.binary[-7:].strip() == "1100011":
        funct3 = PC.binary[-15:-12].strip()
        if funct3 == "000":
            beq(PC)
        elif funct3 == "001":
            bne(PC)
        else:
            print("Invalid Instruction")
    else:
        print("Invalid Instruction")

def Op_J(PC):
    if PC.binary[-7:].strip() == "1101111":
        jal(PC)
    else:
        print("Invalid Instruction")

def Op_A(PC):
    if PC.binary[-7:].strip() == "0000010":
        rst()
    else:
        print("Invalid Instruction")

file =  open(sys.argv[1],'r')
lines = []
lines = file.readlines()
for line in lines:
    line = line.strip()
program = []
for line in lines:
    program.append(PC(line.strip()))
# for p in program:
#     ##print(p.index , p.binary, end = "")

# Program Storages :: --
file.close()
register_storage = {
    "zero": 0,
    "ra": 0,
    "sp": 380,
    "gp": 0,
    "tp": 0,
    "t0": 0,
    "t1": 0,
    "t2": 0,
    "s0": 0,
    "s1": 0,
    "a0": 0,
    "a1": 0,
    "a2": 0,
    "a3": 0,
    "a4": 0,
    "a5": 0,
    "a6": 0,
    "a7": 0,
    "s2": 0,
    "s3": 0,
    "s4": 0,
    "s5": 0,
    "s6": 0,
    "s7": 0,
    "s8": 0,
    "s9": 0,
    "s10": 0,
    "s11": 0,
    "t3": 0,
    "t4": 0,
    "t5": 0,
    "t6": 0
}
# opcode to instruction type::--\
reversed_opcode = {
    "0110011": 'R',  # R-type instructions (add, sub, slt, srl, or, and)
    "0010011": 'I',  # I-type instructions (addi)
    "0000011": 'I',  # I-type instructions (lw)
    "1100111": 'I',  # I-type instructions (jalr)
    "0100011": 'S',  # S-type instructions (sw)
    "1100011": 'B',  # B-type instructions (beq, bne)
    "1101111": 'J',  # J-type instructions (jal)
    "0000010": 'A'   # Custom instructions (rst)
}

reversed_funct3 = {
    "000": ["add", "sub", "addi", "jalr", "beq"],  # 000 functions
    "001": ["bne"],                                 # 001 functions
    "010": ["slt", "lw", "sw"],                    # 010 functions
    "101": ["srl"],                                # 101 functions
    "110": ["or"],                                 # 110 functions
    "111": ["and"]                                 # 111 functions
}

reversed_funct7 = {
    "0000000": ["add", "srl", "or", "and"],  # Standard operations
    "0100000": ["sub"]                        # Sub operation
}

reversed_Register_enco = {
    "00000": "zero",
    "00001": "ra",
    "00010": "sp",
    "00011": "gp",
    "00100": "tp",
    "00101": "t0",
    "00110": "t1",
    "00111": "t2",
    "01000": "s0",
    "01001": "s1",
    "01010": "a0",
    "01011": "a1",
    "01100": "a2",
    "01101": "a3",
    "01110": "a4",
    "01111": "a5",
    "10000": "a6",
    "10001": "a7",
    "10010": "s2",
    "10011": "s3",
    "10100": "s4",
    "10101": "s5",
    "10110": "s6",
    "10111": "s7",
    "11000": "s8",
    "11001": "s9",
    "11010": "s10",
    "11011": "s11",
    "11100": "t3",
    "11101": "t4",
    "11110": "t5",
    "11111": "t6"
}
PC_dict = {}
end = 0
for i in program:
    PC_dict[i.index] = i.binary
    end = max(end,i.index)
    
output_file = open(sys.argv[2],'w')
count = 0
c1 = 1
while(count <= end):
    ##print(c1 , count , end)
    c1 = c1+1 
    register_storage["zero"] = 0
    if program[count//4].binary == "00000000000000000000000001100011":
        output_file.write(f"0b{format(program[count//4].nxt-4,'032b')} ")
        for m in register_storage:
            output_file.write(f"0b{int_to_binary(register_storage[m])} ")
        output_file.write(f"\n")
        
        break
    if program[count//4].binary == "00000000000000000000000000000011":
        ##print("HALT CALLED")
        output_file.write(f"0b{format(program[count//4].nxt,'032b')} ")
        for m in register_storage:
            output_file.write(f"0b{format(register_storage[m],'032b')} ")
        output_file.write(f"\n")
        break
    
    if reversed_opcode[program[count//4].binary[-7:].strip()] == 'R':
        Op_R(program[count//4])
    elif reversed_opcode[program[count//4].binary[-7:].strip()] == 'I':
        Op_I(program[count//4])
    elif reversed_opcode[program[count//4].binary[-7:].strip()] == 'S':
        Op_S(program[count//4])
    elif reversed_opcode[program[count//4].binary[-7:].strip()] == 'B':
        Op_B(program[count//4])
    elif reversed_opcode[program[count//4].binary[-7:].strip()] == 'J':
        Op_J(program[count//4])
    elif reversed_opcode[program[count//4].binary[-7:].strip()] == 'A':
        Op_A(program[count//4])
        
    output_file.write(f"0b{format(program[count//4].nxt,'032b')} ")
    if program[count//4].nxt != 0:
        count = program[count//4].nxt
    else:
        count+=4
    register_storage["zero"] = 0
    
    for m in register_storage:
        output_file.write(f"0b{int_to_binary(register_storage[m])} ")
    output_file.write(f"\n")
    
for i in Memory.memory_locations:
    output_file.write(f"{i}:0b{int_to_binary(Memory.memory_locations[i])}\n")
output_file.close()
