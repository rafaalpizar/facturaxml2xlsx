from pathlib import Path
import re
from factura_electronica.especificacion.factura_electronica_v4_3 import FacturaElectronica
from xsdata.formats.dataclass.parsers import XmlParser

# remove signature from xml because xsdata throws an error if prsent
remove_signature_re = re.compile(r'<(?:\w+:)?Signature.*Signature>', flags=re.S)

# create the parser
parser = XmlParser()
# reads the xml
xml_string = Path("/tmp/temporal/test.xml").read_text()
# remove the signature
xml_no_signature = re.sub(remove_signature_re, "", xml_string)
# parse xml string with FacturaElectronica module
factura = parser.from_string(xml_no_signature, FacturaElectronica)

print(factura)






