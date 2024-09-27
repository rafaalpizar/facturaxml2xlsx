#!/usr/bin/env python3

import argparse
import logging
from factura_electronica.xml2xlsx import Xml2Xlsx

main_logger = logging.getLogger()
main_logger.setLevel(logging.WARNING)

# Set up a stream handler to log to the console
stream_handler = logging.StreamHandler()
stream_handler.setLevel(logging.WARNING)
formatter = logging.Formatter("%(name)s|%(levelname)s|%(message)s")
stream_handler.setFormatter(formatter)
# Add handler to logger
main_logger.addHandler(stream_handler)

def command_line_arguments():
    parser = argparse.ArgumentParser(
        prog="facturaxml2xlsx.py",
        description="Parse several xml files from facturas electrónicas and generate an Excel file",
        epilog="This program does no handle all errors")
    parser.add_argument("-i", "--input", nargs="*", required=True,
                        help="One o more xml files to parse")
    parser.add_argument("-o", "--output", required=True,
                        help="Destination Excel filename")
    parser.add_argument("-v", "--verbose", action="store_const", const=logging.INFO,
                        help="Show extra information about parsing process")
    return parser.parse_args()
        

def main():
    cli = command_line_arguments()
    if cli.verbose:
        main_logger.setLevel(cli.verbose)
        for handler in main_logger.handlers:
            handler.setLevel(cli.verbose)

    main_logger.info("Start Factura Electrónica XML to XLSX conversion")
    main_logger.info("Processing %d files", len(cli.input))
    xml_factura = Xml2Xlsx(cli.input)
    main_logger.info("Process tables")
    xml_factura.table_process()
    main_logger.info("Export to Excel file")
    xml_factura.to_excel(cli.output)
    main_logger.info("Process end")

    
    # xml_file_list = ["/tmp/temporal/test.xml","/tmp/temporal/test.xml"]

    # xml_factura = FactXml2Xlsx(xml_file_list)
    # xml_factura.table_process()
    # xml_factura.to_excel("/tmp/temporal/test.xlsx")

if __name__ == "__main__":
    main()
