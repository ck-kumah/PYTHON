from pathlib import Path
def main():

  symbol_table = {
      "R0": 0, "R1": 1, "R2": 2, "R3": 3,
      "R4": 4, "R5": 5, "R6": 6, "R7": 7,
      "R8": 8, "R9": 9, "R10": 10, "R11": 11,
      "R12": 12, "R13": 13, "R14": 14, "R15": 15,
      "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
      "SCREEN": 16384, "KBD": 24576,
   }
  variable_address = 16
  instruction_counter=0
  cleaned_lines = []
  machine_instructions = []
  file_path=Path(__file__).parent/"Maxassembly.txt"
  with open(file_path) as file:
    for line in file:
     line = line.strip()
     #remove_comments(line)
     removed_comments = remove_comments(line)
     stripped_line = removed_comments.strip()
     if stripped_line !="":
        #print(stripped_line)
        if stripped_line.startswith("(") :
           instruction_counter+=0
           label_sybmol = stripped_line[1:-1]
           if label_sybmol not in symbol_table:
            symbol_table[label_sybmol] = instruction_counter
        else:
           instruction_counter+=1
        cleaned_lines.append(stripped_line)
    for cleaned_line in cleaned_lines:
        if cleaned_line.startswith("@"):
             #print(cleaned_line[1:])
             num_or_alpha = cleaned_line[1:]
             if not num_or_alpha.isdigit() and num_or_alpha not in symbol_table:
                symbol_table[num_or_alpha] = variable_address
                variable_address += 1
             if num_or_alpha.isdigit():     
              machine_instructions.append(Ainstruction_decode(num_or_alpha))
             else:
                machine_instructions.append(Ainstruction_decode(symbol_table[num_or_alpha]))
        else:
           if "(" not in cleaned_line:
              machine_instructions.append(Cinstruction_decode(cleaned_line))

  output_path = file_path.with_suffix('.hack')
  with open(output_path, 'w') as output_file:
     for instruction in machine_instructions:
        output_file.write(instruction + '\n')
              
              
    #print(symbol_table)      
    #print(cleaned_lines)     
     


def Cinstruction_decode(cinstruction):       
     dest_checker = cinstruction.split("=")
     #print(dest_checker)
     if "=" not in cinstruction:
        dest_bits = "000"
        
     else:
        dest_bits=destination_bits_decode(dest_checker[0])
     #print(dest_bits)  
     comp_checker = cinstruction.split(";")
     comp_part = comp_checker[0]
     if "=" in comp_part:
        comp_seperate = comp_part.split("=")
        extract_comp_bit = comp_seperate[1]
     else:
        extract_comp_bit = comp_part
     #print(extract_comp_bit)
     comp_decoder = computation_bits_decode(extract_comp_bit)
     #print(comp_decoder)
     
     if ";" in cinstruction:
      jump_split = cinstruction.split(";")
      jump_part = jump_split[1]
      jump_decoder = jump_bits_decode(jump_part)
     else:
        jump_decoder= "000"
     full_cinstruction = f"111{comp_decoder}{dest_bits}{jump_decoder}"
     return full_cinstruction
     



def  jump_bits_decode(jumpcode):
   jumps = {
      "JGT": "001",
      "JEQ": "010",
      "JGE": "011",
      "JLT": "100",
      "JNE": "101",
      "JLE": "110",
      "JMP": "111",
   }
   return jumps.get(jumpcode)


def computation_bits_decode(compcode):
   computations = {
      "0": "0101010", "1": "0111111", "-1": "0111010",
      "D": "0001100", "A": "0110000", "M": "1110000",
      "!D": "0001101", "!A": "0110001", "!M": "1110001",
      "-D": "0001111", "-A": "0110011", "-M": "1110011",
      "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
      "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
      "D+A": "0000010", "D+M": "1000010",
      "D-A": "0010011", "D-M": "1010011",
      "A-D": "0000111", "M-D": "1000111",
      "D&A": "0000000", "D&M": "1000000",
      "D|A": "0010101", "D|M": "1010101",
   }
   return computations.get(compcode)
  
        
def destination_bits_decode(destbits):
   destinations = {
      "M": "001",
      "D": "010",
      "MD": "011",
      "A": "100",
      "AM": "101",
      "AD": "110",
      "AMD": "111",
   }
   return destinations.get(destbits)







def Ainstruction_decode(address):
    convert_address = int(address)
    #print(convert_address)
    binary_address = bin(convert_address)
    sixteen_bit =binary_address[2:].zfill(16)
    return sixteen_bit

  
   
          
def remove_comments(comment_line):
   uncomment_line = comment_line.split("//")
   return uncomment_line[0]
   
    

















if __name__ == "__main__":
     main()
