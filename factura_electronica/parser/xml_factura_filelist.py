import re
from pathlib import Path
from factura_electronica.especificacion.factura_electronica_v4_3 import FacturaElectronica
from xsdata.formats.dataclass.parsers import XmlParser
import logging

logger = logging.getLogger(__name__)

REMOVE_SIGNATURE_RE = re.compile(r'<(?:\w+:)?Signature.*Signature>', flags=re.S)

class XmlFacturaFileList:
    """Process xml files into dataclasses"""
    def __init__(self, file_list):
        self._xml_parser = XmlParser()
        self.file_list = file_list
        self.factura_dataclass_list = list()
        self._parse_facturas()

    def _remove_signature(self, xml_string):
        """Remove signature tag from xml string because parser fails if present"""
        return re.sub(REMOVE_SIGNATURE_RE, "", xml_string)

    def _load_files(self):
        """Open XML files and store string into a list

        CLASS FIELD UPDATED:
        factura_dataclass_list
        """
        for xmlfile in self.file_list:
            try:
                # reads the xml
                logger.info("%s reading xml file", xmlfile)
                xml_string = Path(xmlfile).read_text()
                # remove signature from xml
                logger.info("%s removing signature", xmlfile) 
                xml_string_nosignature = self._remove_signature(xml_string)
                # parse xml
                logger.info("%s parsing xml file", xmlfile)
                factura_dataclass = self._xml_parser.from_string(xml_string_nosignature, FacturaElectronica)
                self.factura_dataclass_list.append(factura_dataclass)
            except Exception as e:
                logger.warning("Skipping xml file %s due to errors, details: %s", xmlfile, e)
    
        
    def _parse_facturas(self):
        logger.info("Start xml files parse processing")
        self._load_files()

    @property
    def parsed_data(self):
        """List of data class of parsed facturas"""
        return self.factura_dataclass_list

