# SECTION B - TRAFFIC SIGNAL

def traffic_light(currentSignal,isEmergencyVehicleApproaching):
    
    if isEmergencyVehicleApproaching:
        return('IMMEDIATE GREEN')
    match currentSignal:
        case 'RED':
            return 'STOP'
        
        case "YELLOW":
            return "PREPARE TO STOP"

        case "GREEN":
            return "GO"

        case _:
            return "INVALID SIGNAL"

print(traffic_light("RED", False))
print(traffic_light("GREEN", False))
print(traffic_light("YELLOW", False))
print(traffic_light("YELLOW", True))
print(traffic_light("RED", True))    
print(traffic_light("blue", False))    