from lxml import etree

# carregar XML
xml = etree.parse("pessoa.xml")

# pegar o DTD interno do XML
dtd = xml.docinfo.internalDTD

# validar
if dtd.validate(xml):
    print("XML válido segundo o DTD!")
else:
    print("XML inválido!")