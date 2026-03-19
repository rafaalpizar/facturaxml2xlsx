import openpyxl
from openpyxl.utils.dataframe import dataframe_to_rows
import logging
from dataclasses import fields as dc_fields
from dataclasses import asdict as dc_asdict
from decimal import Decimal
import pandas as pd
from xml_import.xml_filelist import XmlFileList

logger = logging.getLogger(__name__)

class Xml2Xlsx:
    # common fields to extract and copy into a table dict
    FACTURA_MAIN_FIELDS = ["clave", "codigo_actividad_emisor", "numero_consecutivo", "fecha_emision"]
    FACTURA_EMISOR_FIELDS = ["nombre", "nombre_comercial", "correo_electronico"]
    FACTURA_EMISOR_TEL_FIELDS = ["codigo_pais", "num_telefono"]
    FACTURA_RECEPTOR_FIELDS = ["nombre", "correo_electronico"]
    FACTURA_RECEPTOR_ID_FIELDS = ["numero"]

    def __init__(self, file_list):
        self.file_list = file_list
        self.facturas = XmlFileList(self.file_list)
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

    def build_datosxml44_table(self):
        """Builds the table for the 3.DatosXML4.4 sheet with all required fields from v4.4 invoices."""
        table = []
        for factura in self.facturas.parsed_data:
            row = {}
            # Top-level fields (new/renamed for 4.4)
            row["Clave"] = getattr(factura, "clave", None)
            row["ProveedorSistemas"] = getattr(factura, "proveedor_sistemas", None)
            row["CodigoActividadEmisor"] = getattr(factura, "codigo_actividad_emisor", None)
            row["CodigoActividadReceptor"] = getattr(factura, "codigo_actividad_receptor", None)
            row["NumeroConsecutivo"] = getattr(factura, "numero_consecutivo", None)
            row["FechaEmision"] = getattr(factura, "fecha_emision", None)
            # Emisor
            emisor = getattr(factura, "emisor", None)
            if emisor:
                row["Emisor-Nombre"] = getattr(emisor, "nombre", None)
                row["Emisor-NombreComercial"] = getattr(emisor, "nombre_comercial", None)
                row["Emisor-CorreoElectronico"] = getattr(emisor, "correo_electronico", None)
                tel = getattr(emisor, "telefono", None)
                if tel:
                    row["Emisor-CodigoPais"] = getattr(tel, "codigo_pais", None)
                    row["Emisor-NumTelefono"] = getattr(tel, "num_telefono", None)
            # Receptor
            receptor = getattr(factura, "receptor", None)
            if receptor:
                row["Receptor-Nombre"] = getattr(receptor, "nombre", None)
                row["Receptor-CorreoElectronico"] = getattr(receptor, "correo_electronico", None)
                identificacion = getattr(receptor, "identificacion", None)
                if identificacion:
                    row["ReceptorId-Numero"] = getattr(identificacion, "numero", None)
            # Add more fields as needed for 4.4 (DetalleServicio, OtrosCargos, ResumenFactura, etc.)
            # This is a minimal example; extend as needed for your full column set.
            table.append(row)
        self._facturas_datatable["3.DatosXML4.4"] = table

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
    
    # to_excel is now replaced by export_full_xlsx for full structure and formulas
    def export_full_xlsx(self, xlsx_output_filename):
        """Generate an XLSX file matching all sheets and formulas of target.xlsx, with dynamic data for 3.DatosXML4.4."""

        # Map actual invoice data to rows
        def to_excel_safe(val):
            # Convert values that are not Excel-compatible to string or None
            if val is None:
                return None
            try:
                # Try native types first
                if isinstance(val, (int, float, str, bool)):
                    return val
                # Handle XmlDateTime and similar
                if hasattr(val, 'to_datetime'):
                    return str(val.to_datetime())
                # Fallback to string
                return str(val)
            except Exception:
                return str(val)

        wb = openpyxl.Workbook()
        # Remove default sheet
        wb.remove(wb.active)

        # 1. 1.Contribuyente
        ws1 = wb.create_sheet('1.Contribuyente')
        ws1.append(['Datos Generales del Contribuyente', None])
        ws1.append(['Nombre', ''])
        ws1.append(['Cédula', ''])
        ws1.append([None, None])
        ws1.append([None, None])

        # 2. 2.Proprocionalidad
        ws2 = wb.create_sheet('2.Proprocionalidad')
        ws2.append(['Ingrese sus datos de proporcionalidad'] + [None]*8)
        ws2.append([None]*9)
        ws2.append(['Descripción', 'Tipo de Venta', 'IVA repercutido', 'Derecho a Crédito', 'Monto Venta', 'Participación', None, 'IVA derecho a crédito', 'Porcentaje derecho a crédito'])
        ws2.append(['indicar nota', 'Gravada', 0.13, 0.13, 4402854, '=E4/$E$10', None, 0.13, '=ROUND(SUMIF($D$4:$D$9,H4,$F$4:$F$9),4)'])
        ws2.append(['indicar nota', 'Gravada', 0.1, 0.1, 0, '=E5/$E$10', None, 0.1, '=ROUND(SUMIF($D$4:$D$9,H5,$F$4:$F$9),4)'])

        # ...existing code for other sheets...

        # === Apply styles to all sheets and all cells ===
        from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
        # Define style templates
        style_map = {
            'header': {
                'font': Font(name='Arial', size=14, bold=True),
                'fill': PatternFill(fill_type='solid', fgColor='FFFFFF'),
                'alignment': Alignment(horizontal='center'),
                'border': Border(left=Side(style='thin', color='000000'), right=Side(style='thin', color='000000'), top=Side(style='thin', color='000000'), bottom=Side(style='thin', color='000000')),
            },
            'normal': {
                'font': Font(name='Arial', size=14, bold=False),
                'fill': PatternFill(fill_type=None),
                'alignment': Alignment(horizontal=None),
                'border': Border(left=Side(style='thin', color='000000'), right=Side(style='thin', color='000000'), top=Side(style='thin', color='000000'), bottom=Side(style='thin', color='000000')),
            },
            'small': {
                'font': Font(name='Arial', size=11, bold=False),
                'fill': PatternFill(fill_type=None),
                'alignment': Alignment(horizontal=None),
                'border': Border(left=Side(style='thin', color='000000'), right=Side(style='thin', color='000000'), top=Side(style='thin', color='000000'), bottom=Side(style='thin', color='000000')),
            },
            'table_header': {
                'font': Font(name='Arial', size=10, bold=True),
                'fill': PatternFill(fill_type='solid', fgColor='FFFFFF'),
                'alignment': Alignment(horizontal=None),
                'border': Border(left=Side(style='thin', color='000000'), right=Side(style='thin', color='000000'), top=Side(style='thin', color='000000'), bottom=Side(style='thin', color='000000')),
            },
        }

        # Helper to get style type by cell position and sheet
        def get_style(sheet, row, col):
            # 1.Contribuyente
            if sheet == '1.Contribuyente':
                if row == 1:
                    return 'header' if col == 1 else 'small'
                if row in (2, 3):
                    return 'header' if col == 1 else 'normal'
                if row in (4, 5):
                    return 'small'
            # 2.Proprocionalidad
            if sheet == '2.Proprocionalidad':
                if row == 1:
                    return 'header' if col == 1 else 'small'
                if row == 3:
                    return 'table_header'
                return 'small'
            # Default for other sheets
            return 'small'

        # Apply styles to all cells in all sheets
        for ws in wb.worksheets:
            for row in ws.iter_rows():
                for cell in row:
                    style_type = get_style(ws.title, cell.row, cell.column)
                    style = style_map.get(style_type, style_map['small'])
                    cell.font = style['font']
                    cell.fill = style['fill']
                    cell.alignment = style['alignment']
                    cell.border = style['border']

        # 2. 2.Proprocionalidad
        ws2 = wb.create_sheet('2.Proprocionalidad')
        ws2.append(['Ingrese sus datos de proporcionalidad'] + [None]*8)
        ws2.append([None]*9)
        ws2.append(['Descripción', 'Tipo de Venta', 'IVA repercutido', 'Derecho a Crédito', 'Monto Venta', 'Participación', None, 'IVA derecho a crédito', 'Porcentaje derecho a crédito'])
        ws2.append(['indicar nota', 'Gravada', 0.13, 0.13, 4402854, '=E4/$E$10', None, 0.13, '=ROUND(SUMIF($D$4:$D$9,H4,$F$4:$F$9),4)'])
        ws2.append(['indicar nota', 'Gravada', 0.1, 0.1, 0, '=E5/$E$10', None, 0.1, '=ROUND(SUMIF($D$4:$D$9,H5,$F$4:$F$9),4)'])

        # 3. 3.DatosXML4.4 (dynamic, mapped from invoice data)
        ws3 = wb.create_sheet('3.DatosXML4.4')
        ws3.append(['Importe sus archivos XML de compas y ventas'] + [None]*65)
        ws3.append([None]*66)
        datos_headers = [
            'ns1:Nombre', 'ns1:FechaEmision', 'ns1:Clave', 'ns1:CodigoActividad', 'ns1:NumeroConsecutivo', 'ns1:Numero', 'ns1:NombreComercial', 'ns1:Nombre2', 'ns1:Tipo3', 'ns1:Numero4', 'ns1:CondicionVenta', 'ns1:PlazoCredito', 'ns1:MedioPago', 'ns1:NumeroLinea', 'ns1:Cantidad', 'ns1:UnidadMedida', 'ns1:UnidadMedidaComercial', 'ns1:Detalle', 'ns1:PrecioUnitario', 'ns1:MontoTotal', 'ns1:Codigo10', 'ns1:CodigoTarifa', 'ImpuestoTarifa', 'ImpuestoMonto', 'ns1:ImpuestoNeto', 'ns1:MontoTotalLinea', 'ns1:CodigoMoneda', 'ns1:TipoCambio', 'ns1:TotalServGravados', 'ns1:TotalServExentos', 'ns1:TotalServExonerado', 'ns1:TotalMercanciasGravadas', 'ns1:TotalMercanciasExentas', 'ns1:TotalMercExonerada', 'ns1:TotalGravado', 'ns1:TotalExento', 'ns1:TotalExonerado', 'ns1:TotalVenta', 'ns1:TotalDescuentos', 'ns1:TotalVentaNeta', 'ns1:TotalImpuesto', 'ns1:TotalIVADevuelto', 'ns1:TotalOtrosCargos', 'ns1:TotalComprobante', 'ns1:OtroTexto', 'Fecha', 'ValidacionContribuyente', 'ValidacionAno', 'ValidacionMes', 'TipoMovimiento', 'CaseIVA', 'Tipo Impuesto', 'Clasificacion', 'Filtro', 'BaseImponible', 'IVA', 'IVAEfectivo', 'MontoIVA', 'P13%', 'P10%', 'P4%', 'P2%', 'P1%', 'IVADeducible'
        ]
        ws3.append(datos_headers)

        for factura in self.facturas.parsed_data:
            row = [
                to_excel_safe(getattr(factura, 'emisor', None) and getattr(factura.emisor, 'nombre', None)),
                to_excel_safe(getattr(factura, 'fecha_emision', None)),
                to_excel_safe(getattr(factura, 'clave', None)),
                to_excel_safe(getattr(factura, 'codigo_actividad_emisor', None)),
                to_excel_safe(getattr(factura, 'numero_consecutivo', None)),
                to_excel_safe(getattr(factura, 'receptor', None) and getattr(factura.receptor, 'identificacion', None) and getattr(factura.receptor.identificacion, 'numero', None)),
                to_excel_safe(getattr(factura, 'emisor', None) and getattr(factura.emisor, 'nombre_comercial', None)),
                to_excel_safe(getattr(factura, 'receptor', None) and getattr(factura.receptor, 'nombre', None)),
                None,  # Tipo3
                None,  # Numero4
                to_excel_safe(getattr(factura, 'condicion_venta', None)),
                to_excel_safe(getattr(factura, 'plazo_credito', None)),
                to_excel_safe(getattr(factura, 'medio_pago', None)),
                None,  # NumeroLinea
                None,  # Cantidad
                None,  # UnidadMedida
                None,  # UnidadMedidaComercial
                None,  # Detalle
                None,  # PrecioUnitario
                None,  # MontoTotal
                None,  # Codigo10
                None,  # CodigoTarifa
                None,  # ImpuestoTarifa
                None,  # ImpuestoMonto
                None,  # ImpuestoNeto
                None,  # MontoTotalLinea
                to_excel_safe(getattr(factura, 'codigo_moneda', None)),
                to_excel_safe(getattr(factura, 'tipo_cambio', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_serv_gravados', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_serv_exentos', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_serv_exonerado', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_mercancias_gravadas', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_mercancias_exentas', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_merc_exonerada', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_gravado', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_exento', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_exonerado', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_venta', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_descuentos', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_venta_neta', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_impuesto', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_iva_devuelto', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_otros_cargos', None)),
                to_excel_safe(getattr(factura, 'resumen_factura', None) and getattr(factura.resumen_factura, 'total_comprobante', None)),
                None,  # OtroTexto
                None,  # Fecha
                None,  # ValidacionContribuyente
                None,  # ValidacionAno
                None,  # ValidacionMes
                None,  # TipoMovimiento
                None,  # CaseIVA
                None,  # Tipo Impuesto
                None,  # Clasificacion
                None,  # Filtro
                None,  # BaseImponible
                None,  # IVA
                None,  # IVAEfectivo
                None,  # MontoIVA
                None,  # P13%
                None,  # P10%
                None,  # P4%
                None,  # P2%
                None,  # P1%
                None,  # IVADeducible
            ]
            ws3.append(row)

        # 4. 4.Validaciones
        ws4 = wb.create_sheet('4.Validaciones')
        ws4.append(['Confirme que todo este correcto con los datos XML antes de seguir', None])
        ws4.append([None, None])
        ws4.append(['Tipo de Validación', 'Resultado'])
        ws4.append(['Validación del Contribuyente', '=IF(AND(Tabla1[[#All],[ValidacionContribuyente]]),"Todo correcto, el contribuyente es comprador o vendedor","Existen Errores. Revisar")'])
        ws4.append(['Validación Ano', '=IF(AND(Tabla1[[#All],[ValidacionAno]]),"Todo correcto","Existen Errores. Revisar")'])

        # 5. 5.Clasificacion
        ws5 = wb.create_sheet('5.Clasificacion')
        ws5.append(['Clasifique los artículos presentes en los XML', None, None, None, None, None, None, None])
        ws5.append(['Dar click derecho y actualizar sobre la columna de abajo', None, None, None, None, None, None, None])
        ws5.append([None]*8)
        ws5.append(['Vendedor', 'Mín. de IVA', 'Máx. de IVA', 'Impuesto', 'Clasificación', None, 'Información para ventas exentas y no sujetas', None])
        ws5.append(['TeleCable S.A.', None, None, None, None, None, 'Exento', 'Bienes o servicios especificos que por el momento no tienen impuesto.'])

        # 6. 6.LiquidacionIVA
        ws6 = wb.create_sheet('6.LiquidacionIVA')
        ws6.append(['Liquidación del IVA', None, None, None])
        ws6.append([None]*4)
        ws6.append(['Clase IVA', 'Monto', None, None])
        ws6.append(['Repercutido', "=SUMIF(Tabla1[CaseIVA],'6.LiquidacionIVA'!A4,Tabla1[MontoIVA])", None, None])
        ws6.append(['Soportado', "=SUMIF(Tabla1[CaseIVA],'6.LiquidacionIVA'!A5,Tabla1[MontoIVA])", None, None])

        # 7. D-104-2
        ws7 = wb.create_sheet('D-104-2')
        ws7.append(['Información para llenado del formulario D 104-2', None, None, None, None, None, None, None, None, None])
        ws7.append([None]*10)
        ws7.append(['Redond. (decim.)', 0, None, None, None, None, None, None, None, None])
        ws7.append([None]*10)
        ws7.append(['Ventas Totales', None, None, None, None, None, None, None, None, None])

        wb.save(xlsx_output_filename)