
from json import dumps
from json import loads

def writing (patient):
    try:
        with open("escritura.txt", "r") as Document: 
            user=Document.readlines()
            for l in user: 
                id=loads(l)
                if id["id"]==patient["id"]:
                    return "El usuario ya existe"
        
        with open("escritura.txt", "a") as Document:
                Document.write(dumps(patient)+'\n')
                return "usuario registrado con exito"
    except FileNotFoundError:
        print("se produjo un error")
        


def login(id, password,ip):
    with open("escritura.txt", "r") as Document:
        lines = Document.readlines()

    for i in range(len(lines)):
        log = loads(lines[i])
        if log["id"] == id:
            if log["password"] == password:
                log["state"] = "Activa"
                log["ip"] = ip
                lines[i] = (dumps(log) + "\n") 
                
                with open("escritura.txt", "w") as Document:
                    Document.writelines(lines)

                return "Contraseña e ID correctos"
            else:
                return "Contraseña incorrecta"

    return "ID no encontrado"



def appointment(id,iddoc,date, time):
    
    with open("escritura.txt", "r") as Document:
        line = Document.readlines()
        for i in line:
            state= loads(i)
            if state["id"] == id:
                if state["state"] == "Activa":
                    break
                else: 
                    return "No inicio sesion correctamente"
    with open("escritura.txt", "r") as Document:
        rlines = Document.readlines()
        for i in rlines:
            line = loads(i)
            if line["id"] == iddoc:
                if line["rool"] == "Doctor":
                    consultation = {}
                    consultation["doc"]= iddoc
                    consultation["date"]= date
                    consultation["time"]= time
                    consultation["patient"]=id 
                    
                    with open("appointment.txt", "a") as Document:
                        Document.write(dumps(consultation)+'\n')
                        return (dumps(consultation))
                else:
                    return "No existe como Doctor"
                
                
def closession(id):
    with open("escritura.txt", "r") as Document:
        lines = Document.readlines()
    for i in range (len(lines)):
        log = loads (lines[i])
        if log["id"] == id:
            log["state"] = ""
            log["ip"] = ""
            lines[i]=(dumps(log)+"\n")
            with open("escritura.txt", "w") as Document:
                    Document.writelines(lines)

            return "Sesion cerrada"
        
def listdoc(id):
    
    with open("escritura.txt", "r") as Document:
        lines = Document.readlines()
        for i in range(len(lines)):
            log = loads(lines[i])
            if log["id"] == id:
                if log["state"] == "Activa": 
                    break  
                else:
                  return "La sesion no esta activa"  
                    
    with open("escritura.txt", "r") as Document:      
        demon = Document.readlines()
        doctors = []
        for dem in demon:
            user = loads(dem)  # user ya es un diccionario
            if user["rool"] == "Doctor":
                doctors.append(user)  
        return doctors
    

