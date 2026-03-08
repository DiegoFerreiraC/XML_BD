import xml.etree.ElementTree as ET

tree = ET.parse('teste.xml')
root = tree.getroot()

for funcionario in root.findall('funcionario'):
    nome = funcionario.find('nome').text
    cargo = funcionario.find('cargo').text
    email = funcionario.find('email').text

    print("-------------------")
    print("Nome:", nome)
    print("Cargo:", cargo)
    print("Email:", email)
    print("-------------------")