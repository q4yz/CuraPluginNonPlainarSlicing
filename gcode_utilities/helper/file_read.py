





def helper_read_gcode_file_to_dic_list(file_path):
    try:

        with open(file_path, 'r') as file:

            lines = file.readlines()  # Read all lines into a list
            return helper_read_gcode_list_to_dic_list(lines)

    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
    except Exception as e:
        print(f"Error reading file: {e}")

def helper_read_gcode_list_to_dic_list(lines) -> list[None] :
    print("start - read_gcode")

    i = 0

    instructions = [None] * len(lines)

    for line in lines:

        if not line:
            continue

        tokens = line.split()
        if tokens:
            instruction = {'command': tokens[0], 'parameters': {}}
            if tokens[0] == "G0" or tokens[0] =="G1":
                for token in tokens[1:]:
                    try:
                        if len(token) > 1:
                            instruction['parameters'][token[0]] = float(token[1:])
                    except ValueError:
                        pass
            else:
                instruction['parameters'] = []
                for token in tokens[1:]:

                    instruction['parameters'].append(token)


            instructions[i] = instruction
            i += 1

    instructions = instructions[:i]
        
    print("end - read_gcode")

    #print(instructions)
    return instructions # , combined




