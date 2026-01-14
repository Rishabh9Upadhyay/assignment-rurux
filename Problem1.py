class Patient:
    def __init__(self, name, pincode, phoneNumber, is_corona):
        self.name = name
        self.pincode = pincode
        self.phoneNumber = phoneNumber
        self.is_corona = is_corona

    def getName(self):
        return self.name
    
    def getPincode(self):
        return self.pincode
    
    def getPhoneNumber(self):
        return self.phoneNumber
    
    def getIs_Corona(self):
        return self.is_corona
    
class CoronaPatient:
    def __init__(self):
        self.patient = []

    def addPatient(self, newPatient):
        self.patient.append(newPatient)
    
    def countPositiveCase(self):
        count = 0
        for p in self.patient:
            if p.getIs_Corona():
                count += 1
        return count
    def getLessCases(self):
        pincode_count = {}
        for p in self.patient:
            if p.getIs_Corona():
                pin = p.getPincode()
                pincode_count[pin] = pincode_count.get(pin, 0)+1
        return min(pincode_count,key=pincode_count.get)
    
p1 = Patient("Harry", 222145, 9026323602, False)
p2 = Patient("Rehan", 220045, 9026315602, True)
p3 = Patient("Harshit", 122145, 9024523602, True)
print(f"The name of person is {p1.getName()}, his pincode is {p1.getPincode()}, his contact number is {p1.getPhoneNumber()} and he is corona {p1.getIs_Corona()}")

C1 = CoronaPatient()
C1.addPatient(p1)
C1.addPatient(p2)
C1.addPatient(p3)
print(f"{C1.countPositiveCase()}")
print(f"{C1.getLessCases()}")