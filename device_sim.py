class ThermostatDevice:
    def __init__(self):
        self.current_temp = 22
        self.min_temp = 16
        self.max_temp = 30

    def receive_command(self, command: str) -> str:
        if not isinstance(command, str) or len(command) > 50:
            return "ERROR: INVALID_COMMAND"
            
        if command.startswith("SET_TEMP:"):
            try:
                temp = int(command.split(":")[1])
                if self.min_temp <= temp <= self.max_temp:
                    self.current_temp = temp
                    return "OK"
                else:
                    return "ERROR: OUT_OF_RANGE"
            except ValueError:
                return "ERROR: INVALID_FORMAT"
                
        elif command == "GET_TEMP":
            return f"TEMP:{self.current_temp}"
            
        else:
            return "ERROR: UNKNOWN_COMMAND"