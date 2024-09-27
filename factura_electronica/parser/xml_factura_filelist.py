import logging
import re
from pathlib import Path
from factura_electronica.especificacion.factura_electronica_v4_3 import FacturaElectronica
from xsdata.formats.dataclass.parsers import XmlParser

logger = logging.getLogger(__name__)

REMOVE_SIGNATURE_RE = re.compile(r'<(?:\w+:)?Signature.*Signature>', flags=re.S)

class XmlFacturaFileList:
    """Process xml files into dataclasses"""
    def __init__(self, file_list):
        self._xml_parser = XmlParser()
        self.file_list = file_list
        self.factura_string_list = list()
        self.factura_dataclass_list = list()
        self._parse_facturas()

    def _remove_signature(self, xml_string):
        """Remove signature tag from xml string because parser fails if present"""
        return re.sub(REMOVE_SIGNATURE_RE, "", xml_string)

    def _load_files(self):
        """Open XML files and store string into a list

        CLASS FIELD UPDATED:
        factura_string_list
        """
        for xmlfile in self.file_list:
            # reads the xml
            xml_string = Path(xmlfile).read_text()
            # remove signature from xml
            xml_string_nosignature = self._remove_signature(xml_string)
            # append xml string to list
            self.factura_string_list.append(xml_string_nosignature)
        
    def _parse_facturas(self):
        self._load_files()
        for factura_string in self.factura_string_list:
            # parse xml string with FacturaElectronica module
            factura_dataclass = self._xml_parser.from_string(factura_string, FacturaElectronica)
            self.factura_dataclass_list.append(factura_dataclass)

    @property
    def parsed_data(self):
        """List of data class of parsed facturas"""
        return self.factura_dataclass_list

