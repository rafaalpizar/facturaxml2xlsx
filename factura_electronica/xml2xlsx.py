import logging
from dataclasses import fields as dc_fields
from dataclasses import asdict as dc_asdict
from decimal import Decimal
import pandas as pd
from factura_electronica.especificacion.factura_electronica_v4_3 import FacturaElectronica
from factura_electronica.parser.xml_factura_filelist import XmlFacturaFileList

logger = logging.getLogger(__name__)

class Xml2Xlsx:
    # common fields to extract and copy into a table dict
    FACTURA_MAIN_FIELDS = ["clave", "codigo_actividad", "numero_consecutivo", "fecha_emision"]
    FACTURA_EMISOR_FIELDS = ["nombre", "nombre_comercial", "correo_electronico"]
    FACTURA_EMISOR_TEL_FIELDS = ["codigo_pais", "num_telefono"]
    FACTURA_RECEPTOR_FIELDS = ["nombre", "correo_electronico"]
    FACTURA_RECEPTOR_ID_FIELDS = ["numero"]

    def __init__(self, file_list):
        self.file_list = file_list
        self.facturas = XmlFacturaFileList(self.file_list)
        # table structure to use in pandas to export excel
        # table structure like {"table1":rowlist, "table2":rowlist}
        self._facturas_datatable = dict()

    def _get_class_fields(self, factura_class, extract_fields, prefix=None):
        """Extract some fields from a factura dataclass to a dictionary"""
        class_fields = dict()
        for field in dc_fields(factura_class):
            if field.name in extract_fields:
                if prefix:
                    final_name = prefix+'-'+field.name
                else:
                    final_name = field.name
                class_fields[final_name] = getattr(factura_class, field.name)
        return class_fields
        
    def _get_common_fields(self, factura_electronica):
        common_info = dict()
        # general fields
        common_info.update(self._get_class_fields(factura_electronica,
                                                  self.FACTURA_MAIN_FIELDS))
        # emisor fields
        common_info.update(self._get_class_fields(factura_electronica.emisor,
                                                  self.FACTURA_EMISOR_FIELDS, prefix="Emisor"))
        # emisor tel fields
        common_info.update(self._get_class_fields(factura_electronica.emisor.telefono,
                                                  self.FACTURA_EMISOR_TEL_FIELDS, prefix="Emisor"))
        # receptor fields
        common_info.update(self._get_class_fields(factura_electronica.receptor,
                                                  self.FACTURA_RECEPTOR_FIELDS, prefix="Receptor"))
        # receptor id fields
        common_info.update(self._get_class_fields(factura_electronica.receptor.identificacion,
                                                  self.FACTURA_RECEPTOR_ID_FIELDS, prefix="ReceptorId"))
        # convert XmlDateTime object to regular DateTime without timezone to export to excel
        common_info["fecha_emision"] = common_info["fecha_emision"].to_datetime().replace(tzinfo=None)
        common_info["anno_emision"] = common_info["fecha_emision"].year
        common_info["mes_emision"] = common_info["fecha_emision"].month
        return common_info

    def _get_single_linea_detalle(self, single_linea_detalle):
        """Return a plain dict from a single linea_detalle information"""
        dict_linea_detalle = dc_asdict(single_linea_detalle)

        # extract impouestos array
        impuestos = dict_linea_detalle.pop('impuesto')
        dict_impuestos = dict()
        count_impuestos = 0
        # impuestos is an dict array and this create a plain dict saved in dict_impuestos
        # ik - impuesto key, iv - impuesto value
        for impuesto in impuestos:
            for ik,iv in impuesto.items():
                key = f'imp{count_impuestos}-{ik}'
                dict_impuestos[key] = iv
            count_impuestos += 1

        # extract descuento array
        descuentos = dict_linea_detalle.pop('descuento')
        dict_descuentos = dict()
        count_descuentos = 0
        # descuentos is an dict array and this create a plain dict saved in dict_descuentos
        # dk - descuento key, dv - descuento value
        for descuento in descuentos:
            for dk,dv in descuento.items():
                key = f'desc{count_descuentos}-{dk}'
                dict_descuentos[key] = dv
            count_descuentos += 1

        # update main dictionary
        dict_linea_detalle.update(dict_descuentos)
        dict_linea_detalle.update(dict_impuestos)
        return dict_linea_detalle

    def _get_lineas_detalle(self, linea_detalle_list):
        """Return a dict list from an array of linea_detalle information"""
        lineas = list()
        for ld in linea_detalle_list:
            lineas.append(self._get_single_linea_detalle(ld))
        return lineas

    def _get_otros_cargos(self, otros_cargos_list):
        """Return otros cargos array as a dict list"""
        cargos = list()
        for i in otros_cargos_list:
            otro_cargo = dc_asdict(i)
            cargos.append(otro_cargo)
        return cargos

    def _get_resumen_factura(self, resumen_factura, otros_textos):
        """Return dict with an union from resumen_factura and otros_textos"""
        resumen = dc_asdict(resumen_factura)
        otros = dict()
        otros_index = 0
        for i in otros_textos:
            # get otro_texto value
            otros[f"otros-{otros_index}"] = getattr(i, "value")
            otros_index += 1
        resumen.update(otros)
        return resumen

    def create_table_union(self, *args):
        """Create a list of dict from arguments whether dict or list"""
        table = list()
        common = dict()
        for i in args:
            # if argument is a dict, added to a common dict
            if isinstance(i, dict):
                common.update(i)
        for i in args:
            # if argument is a list, iterate over, concatenate with common and add to table.
            if isinstance(i, list):
                for j in i:
                    # concatename dicts: common and j
                    table.append(dict(common, **j))
        # if table is empty that means there where no list in the arguments, so just add common to table.
        if len(table) == 0:
            table.append(common)
        return table
    
    def table_process(self):
        """Creates a dict to store table common information"""
        table_detalle = list()
        table_resumen = list()
        table_otros_cargos = list()
        for factura in self.facturas.parsed_data:
            common_info = self._get_common_fields(factura)
            lineas_detalle = self._get_lineas_detalle(factura.detalle_servicio.linea_detalle)
            otros_cargos = self._get_otros_cargos(factura.otros_cargos)
            resumen =  self._get_resumen_factura(factura.resumen_factura, factura.otros.otro_texto)
            # concatenate extracted info info tables list
            table_detalle = table_detalle + self.create_table_union(common_info, lineas_detalle)
            table_otros_cargos = table_otros_cargos + self.create_table_union(common_info, otros_cargos)
            table_resumen = table_resumen + self.create_table_union(common_info, resumen)
        # create table data structure to export
        self._facturas_datatable["detalle"] = table_detalle
        self._facturas_datatable["otros_cargos"] = table_otros_cargos
        self._facturas_datatable["resumen"] = table_resumen

    def table_decimal_to_float(self):
        """Convert item from Decimal to float"""
        # iterate over sheets
        for k1 in self._facturas_datatable.keys():
            # iterate over rows
            for l2 in range(len(self._facturas_datatable[k1])):
                # iterate over cells
                for k3 in self._facturas_datatable[k1][l2].keys():
                    if isinstance(self._facturas_datatable[k1][l2][k3], Decimal):
                        # convert decimal object to float object
                        self._facturas_datatable[k1][l2][k3] = float(self._facturas_datatable[k1][l2][k3])
    
    def to_excel(self, xlsx_output_filename):
        # Convert decimals to floats
        self.table_decimal_to_float()
        # Create a Pandas Excel writer using XlsxWriter as the engine
        with pd.ExcelWriter(xlsx_output_filename, engine='xlsxwriter', datetime_format='YYYY-MM-DD HH:MM:SS') as writer:
            for sheet_name, records in self._facturas_datatable.items():
                df = pd.DataFrame(records)
                df.to_excel(writer, sheet_name=sheet_name, index=True)
            
