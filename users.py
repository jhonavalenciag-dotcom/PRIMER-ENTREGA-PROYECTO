from funcion import appointment,writing,login, closession, listdoc

# This function must return the list of doctors, user with user_id must be a patient and have an open session
def doctorsList(user_id):
    # Include the code to return the list of doctors
    listOfDoctors=listdoc(user_id)


    
    return listOfDoctors

def openSession(user_id, password, ip):
    # Include here the call of function you coded to open session. Store ip string in your field for open session.
    # Your function should return a message string.
    msg=login(user_id,password,ip)  
    
    return msg
    
def closeSession(user_id):
    # Include here the call of function you coded to close session. Store an empty string in your field for open session.
    # Your function should return a message string.
    msg=closession(user_id)
    
    return msg

  

def registerUser(name, user_id, role, password):
    # Include here the call of function you coded to register users.
    # Your function should return a message string.
    patient={}
    patient["name"]=name
    patient["id"]=user_id
    patient["rool"]=role
    patient["password"]=password
    patient["ip"]=""
    patient["state"]=""

    msg=writing(patient)
    
    return msg

def addAppointment(user_id, doctor_id, date, time):
    # Include here the call of function you coded to add appointments.
    # Your function should return a message string.
    
    msg=appointment (user_id,doctor_id,date,time)
    
    return msg