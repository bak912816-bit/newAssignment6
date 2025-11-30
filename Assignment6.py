print("_______________STEP1:Setup and Data Modeling__________________________")
from dataclasses import dataclass
@dataclass
class DesalinationProject:
    name:str 
    location: str  
    capacity_million_m3: float  
    status:str 
    partners:list
print("_________________STEP2________________________________________")
RAW_DATA = """name,location,capacity_million_m3,status,partners 
Agadir Desalination Plant,Agadir,275,Operational,Cox;AMEA Power 
Casablanca Mega-Plant,Casablanca,548,Under construction,ACCIONA;Green of Africa;AfriquiaGaz 
Dakhla Atlantic Plant,Dakhla,300,Under construction,DAWEC;Ministry of Energy 
Laâyoune Extension,Laâyoune,200,Funding secured,AMEA Power;Government of Morocco 
Safi Industrial Plant,Safi,150,Operational,OCP Group 
Jorf Lasfar Desal,Jorf Lasfar,100,Industrial,OCP Group""" 
print("___________________STEP3______________________________________")
projects=[]
data_lines=RAW_DATA.splitlines()
for line in data_lines[1:]:
    fields=line.split(",")
    print(fields)
    capacity_float=float(fields[2])
    projects.append(DesalinationProject(
        name=fields[0],
        location= fields[1],
        capacity_million_m3= float(fields[2]),
        status=fields[3],
        partners= fields[4].split(";")
    ))
for project in projects:
    print(f"Le nom du projet est: {project.name},la location du projet est: {project.location},le statut du projet est: {project.status}")
print(f"le dernier projet est: {project.name}")
for i in range(len(projects)):
        project=projects[i]
        if project.status not in  ["Operational"]:
            old_capacity = project.capacity_million_m3 
            new_capacity = round(old_capacity*1.15, 1)
            projects[i].capacity_million_m3 = new_capacity
            print(f"MUTATION: {project.name:<29} | {old_capacity:.1f} -> {new_capacity:.1f}")
for project in projects:
     if project.name== "Casablanca Mega-Plant":
          project.status="Inauguration 2026"
          print(project)
all_partners=[]
for project in projects:
    all_partners.extend(project.partners)
unique_partners = sorted(list(set(all_partners)))
print(f"Partenaires uniques (triés): {unique_partners}")
print("__________________STEP4:Analysis, Testing, and Dashboard ___________________")
total_billion=0
total_capacity=0
operational_count=0 
largest_capacity=-1
largest_project=""
for project in projects:
    total_capacity=total_capacity+project.capacity_million_m3
    total_billion=(total_capacity/1000)
    if project.status=="Operational":
        operational_count=operational_count+1
    if project.capacity_million_m3 > largest_capacity:
        largest_capacity = project.capacity_million_m3
        largest_project_name = project.name
        largest_location = project.location
print(f"Capacité totale (millions m3) : {total_capacity:.1f}")
print(f"Capacité totale (milliards m3) : {total_billion:.2f}")
print(f"Projets opérationnels : {operational_count}")
print("_____________________Unit Testing:difficulté rencontrer pour run les test_____________________________")
capacity_of_the_Casablanca_project_after_mutation = 0.0
for p in projects:
    if p.name == "Casablanca Mega-Plant":
        capacity_of_the_Casablanca_project_after_mutation = round(p.capacity_million_m3, 1)
print(capacity_of_the_Casablanca_project_after_mutation)
def run_tests(projects_list, total_cap_billion, operational_count):
    print("\n" + "="*30)
    print("TESTS D'ASSERTION")
    print("="*30)
    assert len(projects_list) == 6, f"Test 1 Échoué: Longueur attendue 6, obtenue {len(projects_list)}"
    assert capacity_of_the_Casablanca_project_after_mutation == 630.2, f"Test 2 Échoué: Capacité Casablanca attendue 630.2, obtenue {capacity_of_the_Casablanca_project_after_mutation}"
    assert operational_count == 3, f"Test 3 Échoué: Opérationnels attendus 3, obtenus {operational_count}"
    assert round(total_cap_billion, 2) == 1.76, f"Test 4 Échoué: Capacité totale attendue 1.76, obtenue {round(total_cap_billion, 2)}"
    print("✔ Tous les tests ont réussi")
    return "Tests terminés"
print(run_tests(projects, total_billion, operational_count))
print("________________Step 3: Print the final dashboard_____________")
print("\n"+"="*60)
print("Morocco National Desalination Program - November 2025 ")
print("\n"+"="*60)
print(f"{'Total plants registered':<29} : {len(projects)}")
print(f"{'Total annual capacity':<29} : {total_billion:.2f} billion m3")
print(f"{'Operational plants':<29}:  {operational_count}")
print(f"{'largest project':<29}: {largest_project_name}")
print(f"{'':<27}   ({largest_location}) - {largest_capacity:.1f} million m3/year")
print(f"{'Unique partners':<27} : {'; '.join(unique_partners)}")







