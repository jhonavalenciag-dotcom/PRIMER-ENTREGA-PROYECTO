from project_client import Client

# Intenta registrar un usuario
name="Pedro"
password="D98"
role="Doctor"
id=8595
url="http://localhost:80"

project_client=Client(url)

print(project_client.registerUser(name,id,role,password))


# Inicia sesión con usuario
print(project_client.openSession(id,password))

# Obtiene la lista de médicos
print(project_client.getDoctorsList(id))
doctorid=9535
date="2026-01-01"
time="12:00"


# Solicita una cita con un médico
print(project_client.addAppointment(id,doctorid,date,time))



# Cierra sesión con usuario
print(project_client.closeSession(id))

