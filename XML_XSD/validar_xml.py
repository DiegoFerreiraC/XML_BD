from lxml import etree

# carregar XSD
with open("pessoa.xsd", "rb") as f:
    schema_root = etree.XML(f.read())
    schema = etree.XMLSchema(schema_root)

# carregar XML
with open("pessoa.xml", "rb") as f:
    xml_doc = etree.XML(f.read())

# validar
if schema.validate(xml_doc):
    print("XML válido!")
else:
    print("XML inválido!")