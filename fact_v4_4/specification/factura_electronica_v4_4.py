from dataclasses import dataclass, field
from decimal import Decimal
from enum import Enum
from typing import List, Optional

from xsdata.models.datatype import XmlDateTime

__NAMESPACE__ = "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica"


class CodigoComercialSurtidoTipoSurtido(Enum):
    """
    :cvar VALUE_01: Código del producto del vendedor
    :cvar VALUE_02: Código del producto del comprador
    :cvar VALUE_03: código del producto asignado por la industria
    :cvar VALUE_04: código de uso interno
    :cvar VALUE_99: Otros
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_99 = "99"


class CodigoDescuentoType(Enum):
    """
    Los tipos de descuentos a utilizar en el campo "Código del Descuento" del
    Descuento.

    :cvar VALUE_01: Descuento por Regalía
    :cvar VALUE_02: Descuento por Regalía IVA Cobrado al Cliente
    :cvar VALUE_03: Descuento por Bonificación
    :cvar VALUE_04: Descuento por volumen
    :cvar VALUE_05: Descuento por Temporada (estacional)
    :cvar VALUE_06: Descuento promocional
    :cvar VALUE_07: Descuento Comercial
    :cvar VALUE_08: Descuento por frecuencia
    :cvar VALUE_09: Descuento sostenido
    :cvar VALUE_99: Otros descuentos
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_08 = "08"
    VALUE_09 = "09"
    VALUE_99 = "99"


class CodigoImpuestoType(Enum):
    """
    Código del impuesto: 01 Impuesto al valor agregado, 02 Impuesto Selectivo de
    Consumo, 03 Impuesto único a los combustivos, 04 Impuesto específico de bebidas
    alcohólicas, 05 Impuesto específico sobre las bebidas envasadas sin contenido
    alcohólico y jabones de tocador, 06 Impuesto a los productos de tabaco, 07 IVA
    (cálculo especial), 08 IVA Regimen de Bienes Usados (Factor), 12 Impuesto
    Especifico al cemento, 99 Otros.

    :cvar VALUE_01: Impuesto al Valor Agregado
    :cvar VALUE_02: Impuesto Selectivo de Consumo
    :cvar VALUE_03: Impuesto unico a los combustivos
    :cvar VALUE_04: Impuesto especifico de bebidas alcohólicas
    :cvar VALUE_05: impuesto especifico sobre las bebidas envasadas sin
        contenido alcoholico y jabones de tocador
    :cvar VALUE_06: impuesto a los productos de tabaco
    :cvar VALUE_07: IVA (cálculo especial)
    :cvar VALUE_08: IVA Régimen de Bienes Usados (Factor)
    :cvar VALUE_12: Impuesto Especifico al Cemento
    :cvar VALUE_99: Otros
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_08 = "08"
    VALUE_12 = "12"
    VALUE_99 = "99"


class CodigoMonedaTypeCodigoMoneda(Enum):
    AED = "AED"
    AFN = "AFN"
    ALL = "ALL"
    AMD = "AMD"
    ANG = "ANG"
    AOA = "AOA"
    ARS = "ARS"
    AUD = "AUD"
    AWG = "AWG"
    AZN = "AZN"
    BAM = "BAM"
    BBD = "BBD"
    BDT = "BDT"
    BGN = "BGN"
    BHD = "BHD"
    BIF = "BIF"
    BMD = "BMD"
    BND = "BND"
    BOB = "BOB"
    BOV = "BOV"
    BRL = "BRL"
    BSD = "BSD"
    BTN = "BTN"
    BWP = "BWP"
    BYR = "BYR"
    BZD = "BZD"
    CAD = "CAD"
    CDF = "CDF"
    CHE = "CHE"
    CHF = "CHF"
    CHW = "CHW"
    CLF = "CLF"
    CLP = "CLP"
    CNY = "CNY"
    COP = "COP"
    COU = "COU"
    CRC = "CRC"
    CUC = "CUC"
    CUP = "CUP"
    CVE = "CVE"
    CZK = "CZK"
    DJF = "DJF"
    DKK = "DKK"
    DOP = "DOP"
    DZD = "DZD"
    EGP = "EGP"
    ERN = "ERN"
    ETB = "ETB"
    EUR = "EUR"
    FJD = "FJD"
    FKP = "FKP"
    GBP = "GBP"
    GEL = "GEL"
    GHS = "GHS"
    GIP = "GIP"
    GMD = "GMD"
    GNF = "GNF"
    GTQ = "GTQ"
    GYD = "GYD"
    HKD = "HKD"
    HNL = "HNL"
    HRK = "HRK"
    HTG = "HTG"
    HUF = "HUF"
    IDR = "IDR"
    ILS = "ILS"
    INR = "INR"
    IQD = "IQD"
    IRR = "IRR"
    ISK = "ISK"
    JMD = "JMD"
    JOD = "JOD"
    JPY = "JPY"
    KES = "KES"
    KGS = "KGS"
    KHR = "KHR"
    KMF = "KMF"
    KPW = "KPW"
    KRW = "KRW"
    KWD = "KWD"
    KYD = "KYD"
    KZT = "KZT"
    LAK = "LAK"
    LBP = "LBP"
    LKR = "LKR"
    LRD = "LRD"
    LSL = "LSL"
    LYD = "LYD"
    MAD = "MAD"
    MDL = "MDL"
    MGA = "MGA"
    MKD = "MKD"
    MMK = "MMK"
    MNT = "MNT"
    MOP = "MOP"
    MRO = "MRO"
    MUR = "MUR"
    MVR = "MVR"
    MWK = "MWK"
    MXN = "MXN"
    MXV = "MXV"
    MYR = "MYR"
    MZN = "MZN"
    NAD = "NAD"
    NGN = "NGN"
    NIO = "NIO"
    NOK = "NOK"
    NPR = "NPR"
    NZD = "NZD"
    OMR = "OMR"
    PAB = "PAB"
    PEN = "PEN"
    PGK = "PGK"
    PHP = "PHP"
    PKR = "PKR"
    PLN = "PLN"
    PYG = "PYG"
    QAR = "QAR"
    RON = "RON"
    RSD = "RSD"
    RUB = "RUB"
    RWF = "RWF"
    SAR = "SAR"
    SBD = "SBD"
    SCR = "SCR"
    SDG = "SDG"
    SEK = "SEK"
    SGD = "SGD"
    SHP = "SHP"
    SLL = "SLL"
    SOS = "SOS"
    SRD = "SRD"
    SSP = "SSP"
    STD = "STD"
    SVC = "SVC"
    SYP = "SYP"
    SZL = "SZL"
    THB = "THB"
    TJS = "TJS"
    TMT = "TMT"
    TND = "TND"
    TOP = "TOP"
    TRY = "TRY"
    TTD = "TTD"
    TWD = "TWD"
    TZS = "TZS"
    UAH = "UAH"
    UGX = "UGX"
    USD = "USD"
    USN = "USN"
    UYI = "UYI"
    UYU = "UYU"
    UZS = "UZS"
    VEF = "VEF"
    VND = "VND"
    VUV = "VUV"
    WST = "WST"
    XAF = "XAF"
    XCD = "XCD"
    XDR = "XDR"
    XOF = "XOF"
    XPF = "XPF"
    XSU = "XSU"
    XUA = "XUA"
    YER = "YER"
    ZAR = "ZAR"
    ZMW = "ZMW"
    ZWL = "ZWL"


class CodigoReferenciaType(Enum):
    """
    :cvar VALUE_01: Anula documento de referencia
    :cvar VALUE_02: Corrige texto de ocumento de referencia
    :cvar VALUE_04: Referencia a otro documento
    :cvar VALUE_05: Sustituye comprobante provisional por contigencia
    :cvar VALUE_06: Devolución de mercancía
    :cvar VALUE_07: Sustituye comprobante electrónico
    :cvar VALUE_08: Factura Endosada
    :cvar VALUE_09: Nota de crédito financiera
    :cvar VALUE_10: Nota de débito financiera
    :cvar VALUE_11: Proveedor No Domiciliado
    :cvar VALUE_12: Crédito por exoneración posterior a la facturación
    :cvar VALUE_99: Otros
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_08 = "08"
    VALUE_09 = "09"
    VALUE_10 = "10"
    VALUE_11 = "11"
    VALUE_12 = "12"
    VALUE_99 = "99"


class CodigoTarifaIvatype(Enum):
    """
    Cuando se trata del IVA las tarifas y códigos a utilizar son las siguientes.

    :cvar VALUE_01: Tarifa 0% (Artículo 32, num 1, RLIVA)
    :cvar VALUE_02: Tarifa reducida 1%
    :cvar VALUE_03: Tarifa reducida 2%
    :cvar VALUE_04: Tarifa reducida 4%
    :cvar VALUE_05: Transitorio 0%
    :cvar VALUE_06: Transitorio 4%
    :cvar VALUE_07: Tarifa transitoria 8%
    :cvar VALUE_08: Tarifa general 13%
    :cvar VALUE_09: Tarifa reducida 0.5%
    :cvar VALUE_10: Tarifa Exenta
    :cvar VALUE_11: Tarifa 0% sin derecho a crédito
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_08 = "08"
    VALUE_09 = "09"
    VALUE_10 = "10"
    VALUE_11 = "11"


class CodigoTypeTipo(Enum):
    """
    :cvar VALUE_01: Código del producto del vendedor
    :cvar VALUE_02: Código del producto del comprador
    :cvar VALUE_03: código del producto asignado por la industria
    :cvar VALUE_04: código de uso interno
    :cvar VALUE_99: Otros
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_99 = "99"


class ExoneracionTypeNombreInstitucion(Enum):
    """
    :cvar VALUE_01: Ministerio de Hacienda
    :cvar VALUE_02: Ministerio de Relaciones Exteriores y Culto
    :cvar VALUE_03: Ministerio de Agricultura y Ganadería
    :cvar VALUE_04: Ministerio de Economía, Industria y Comercio
    :cvar VALUE_05: Cruz Roja Costarricense
    :cvar VALUE_06: Benemérito Cuerpo de Bomberos de Costa Rica
    :cvar VALUE_07: Asociación Obras del Espíritu Santo
    :cvar VALUE_08: Federación Cruzada Nacional de protección al Anciano
        (Fecrunapa)
    :cvar VALUE_09: Escuela de Agricultura de la Región Húmeda (EARTH)
    :cvar VALUE_10: Instituto Centroamericano de Administración de
        Empresas (INCAE)
    :cvar VALUE_11: Junta de Protección Social (JPS)
    :cvar VALUE_12: Autoridad Reguladora de los Servicios Públicos
        (Aresep)
    :cvar VALUE_99: Otros
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_08 = "08"
    VALUE_09 = "09"
    VALUE_10 = "10"
    VALUE_11 = "11"
    VALUE_12 = "12"
    VALUE_99 = "99"


class FacturaElectronicaCondicionVenta(Enum):
    """
    :cvar VALUE_01: Contado
    :cvar VALUE_02: Crédito
    :cvar VALUE_03: Consignación
    :cvar VALUE_04: Apartado
    :cvar VALUE_05: Arrendamiento con opción de compra
    :cvar VALUE_06: Arrendamiento en función financiera
    :cvar VALUE_07: Cobro a favor de un tercero
    :cvar VALUE_08: Servicios prestados al Estado a crédito
    :cvar VALUE_10: Venta a crédito en IVA hasta 90 días (Artículo 27,
        LIVA)
    :cvar VALUE_12: Venta Mercancía No Nacionalizada
    :cvar VALUE_13: Venta Bienes Usados No Contribuyente
    :cvar VALUE_14: Arrendamiento Operativo
    :cvar VALUE_15: Arrendamiento Financiero
    :cvar VALUE_99: Otros
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_08 = "08"
    VALUE_10 = "10"
    VALUE_12 = "12"
    VALUE_13 = "13"
    VALUE_14 = "14"
    VALUE_15 = "15"
    VALUE_99 = "99"


class IdentificacionTypeTipo(Enum):
    """
    :cvar VALUE_01: Cedula Fisica
    :cvar VALUE_02: Cedula Juridica
    :cvar VALUE_03: DIMEX
    :cvar VALUE_04: NITE
    :cvar VALUE_05: Extranjero No Domiciliado
    :cvar VALUE_06: No Contribuyente
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"


class LineaDetalleSurtidoIvacobradoFabricaSurtido(Enum):
    """
    :cvar VALUE_01: Venta de bienes con IVA según el sistema especial de
        determinación de IVA a nivel de fábrica (Se utiliza cuando se
        está cobrando el IVA a nivel de fábrica
    :cvar VALUE_02: Ventas exentas según el sistema especial de
        determinación de IVA a nivel de fábrica, mayorista y aduanas (se
        utiliza cuando el producto se encuentra exento ya que el bien
        soporto el cobro de impuestos a nivel de fábrica).
    """

    VALUE_01 = "01"
    VALUE_02 = "02"


class LineaDetalleIvacobradoFabrica(Enum):
    """
    :cvar VALUE_01: Venta de bienes con IVA según el sistema especial de
        determinación de IVA a nivel de fábrica (Se utiliza cuando se
        está cobrando el IVA a nivel de fábrica
    :cvar VALUE_02: Ventas exentas según el sistema especial de
        determinación de IVA a nivel de fábrica, mayorista y aduanas (se
        utiliza cuando el producto se encuentra exento ya que el bien
        soporto el cobro de impuestos a nivel de fábrica).
    """

    VALUE_01 = "01"
    VALUE_02 = "02"


class MedioPagoTipoMedioPago(Enum):
    """
    :cvar VALUE_01: Efectivo
    :cvar VALUE_02: Tarjeta
    :cvar VALUE_03: Cheque
    :cvar VALUE_04: Transferencia - depósito bancario
    :cvar VALUE_05: Recaudado por terceros
    :cvar VALUE_06: SINPE MOVIL
    :cvar VALUE_07: Plataforma Digital
    :cvar VALUE_99: Otros
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_99 = "99"


@dataclass
class TelefonoType:
    """
    :ivar codigo_pais: Código del país
    :ivar num_telefono: Número de teléfono
    """

    codigo_pais: Optional[int] = field(
        default=None,
        metadata={
            "name": "CodigoPais",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "total_digits": 3,
        },
    )
    num_telefono: Optional[int] = field(
        default=None,
        metadata={
            "name": "NumTelefono",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "min_inclusive": 100,
            "max_inclusive": 99999999999999999999,
        },
    )


class TipoDocOtrosCargosType(Enum):
    """
    Tipo de documento otros cargos.

    :cvar VALUE_01: Contribución parafiscal
    :cvar VALUE_02: Timbre de la Cruz Roja
    :cvar VALUE_03: Timbre de Benemérito Cuerpo de Bomberos de Costa
        Rica
    :cvar VALUE_04: Cobro de un tercero
    :cvar VALUE_05: Costos de Exportación
    :cvar VALUE_06: Impuesto de servicio 10%
    :cvar VALUE_07: Timbre de Colegios Profesionales
    :cvar VALUE_08: Depósitos de Garantía
    :cvar VALUE_09: Multas o Penalizaciones
    :cvar VALUE_10: Intereses Moratorios
    :cvar VALUE_99: Otros Cargos
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_08 = "08"
    VALUE_09 = "09"
    VALUE_10 = "10"
    VALUE_99 = "99"


class TipoDocReferenciaType(Enum):
    """
    :cvar VALUE_01: Factura electrónica
    :cvar VALUE_02: Nota de debido electrónica
    :cvar VALUE_03: nota de crédito electrónica
    :cvar VALUE_04: Tiquete electrónico
    :cvar VALUE_05: Nota de despacho
    :cvar VALUE_06: Contrato
    :cvar VALUE_07: Procedimiento
    :cvar VALUE_08: Comprobante emitido en contigencia
    :cvar VALUE_09: Devolución mercadería
    :cvar VALUE_10: Comprobante electrónico rechazado por el Ministerio
        de Hacienda
    :cvar VALUE_11: Sustituye factura rechazada por el Receptor del
        comprobante
    :cvar VALUE_12: Sustituye Factura de exportación
    :cvar VALUE_13: Facturación mes vencido
    :cvar VALUE_99: Otros
    :cvar VALUE_14: Comprobante aportado por contribuyente de Régimen
        Especial.
    :cvar VALUE_15: Sustituye una Factura electrónica de Compra
    :cvar VALUE_16: Comprobante de Proveedor No Domiciliado
    :cvar VALUE_17: Nota de Crédito a Factura Electrónica de Compra
    :cvar VALUE_18: Nota de Débito a Factura Electrónica de Compra
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_08 = "08"
    VALUE_09 = "09"
    VALUE_10 = "10"
    VALUE_11 = "11"
    VALUE_12 = "12"
    VALUE_13 = "13"
    VALUE_99 = "99"
    VALUE_14 = "14"
    VALUE_15 = "15"
    VALUE_16 = "16"
    VALUE_17 = "17"
    VALUE_18 = "18"


class TipoExoneracionType(Enum):
    """
    Tipo de documento de exoneración o de autorización.

    :cvar VALUE_01: Compras autorizadas por la Dirección General de
        Tributación
    :cvar VALUE_02: Ventas exentas a diplomáticos
    :cvar VALUE_03: Autorizado por Ley Especial
    :cvar VALUE_04: Exenciones Dirección General de Hacienda
        Autorización Local Genérica
    :cvar VALUE_05: Exenciones Dirección General de Hacienda Transitorio
        V (servicios de ingeniería, arquitectura, topografía obra civil)
    :cvar VALUE_06: Servicios turísticos inscritos ante el Instituto
        Costarricense de Turismo (ICT)
    :cvar VALUE_07: Transitorio XVII (Recolección, Clasificación,
        almacenamiento de Reciclaje y reutilizable)
    :cvar VALUE_08: Exoneración a Zona Franca
    :cvar VALUE_09: Exoneración de servicios complementarios para la
        exportación articulo 11 RLIVA
    :cvar VALUE_10: Órgano de las corporaciones municipales
    :cvar VALUE_11: Exenciones Dirección General de Hacienda
        Autorización de Impuesto Local Concreta
    :cvar VALUE_99: Otros
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_08 = "08"
    VALUE_09 = "09"
    VALUE_10 = "10"
    VALUE_11 = "11"
    VALUE_99 = "99"


class TipoTransaccionType(Enum):
    """
    Tipos de transacción para el caso de transacciones con tratamientos tributarios
    específicos.

    :cvar VALUE_01: Venta Normal de Bienes y Servicios (Transacción
        General)
    :cvar VALUE_02: Mercancía de Autoconsumo exento
    :cvar VALUE_03: Mercancía de Autoconsumo gravado
    :cvar VALUE_04: Servicio de Autoconsumo exento
    :cvar VALUE_05: Servicio de Autoconsumo gravado
    :cvar VALUE_06: Cuota de afiliación
    :cvar VALUE_07: Cuota de afiliación Exenta
    :cvar VALUE_08: Bienes de Capital para el emisor
    :cvar VALUE_09: Bienes de Capital para el receptor
    :cvar VALUE_10: Bienes de Capital para el emisor y el receptor
    :cvar VALUE_11: Bienes de capital de autoconsumo exento para el
        emisor
    :cvar VALUE_12: Bienes de capital sin contraprestación a terceros
        exento para el emisor
    :cvar VALUE_13: Sin contraprestación a terceros
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_08 = "08"
    VALUE_09 = "09"
    VALUE_10 = "10"
    VALUE_11 = "11"
    VALUE_12 = "12"
    VALUE_13 = "13"


@dataclass
class UbicacionType:
    provincia: Optional[str] = field(
        default=None,
        metadata={
            "name": "Provincia",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "total_digits": 1,
            "pattern": r"\d",
        },
    )
    canton: Optional[str] = field(
        default=None,
        metadata={
            "name": "Canton",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "total_digits": 2,
            "pattern": r"\d\d",
        },
    )
    distrito: Optional[str] = field(
        default=None,
        metadata={
            "name": "Distrito",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "total_digits": 2,
            "pattern": r"\d\d",
        },
    )
    barrio: Optional[str] = field(
        default=None,
        metadata={
            "name": "Barrio",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "min_length": 5,
            "max_length": 50,
        },
    )
    otras_senas: Optional[str] = field(
        default=None,
        metadata={
            "name": "OtrasSenas",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "min_length": 5,
            "max_length": 250,
        },
    )


class UnidadMedidaType(Enum):
    """
    Unidades de Medida basadas en el estándar RTC 443:2010.

    :cvar VALUE_1: uno (índice de refracción)
    :cvar ACUTE_ACCENT: minuto
    :cvar ACUTE_ACCENT_ACUTE_ACCENT: segundo
    :cvar C: grado Celsius
    :cvar VALUE_1_M: 1 por metro
    :cvar A: Ampere
    :cvar A_M: ampere por metro
    :cvar A_M_1: ampere por metro cuadrado
    :cvar ACV: Activo Virtual
    :cvar AL: Alquiler de uso habitacional
    :cvar ALC: Alquiler de uso comercial
    :cvar B: bel
    :cvar BQ: Becquerel
    :cvar C_1: coulomb
    :cvar C_KG: coulomb por kilogramo
    :cvar C_M: coulomb por metro cuadrado
    :cvar C_M_1: coulomb por metro cúbico
    :cvar CC: Cajuela de café
    :cvar CD: Candela
    :cvar CD_M: candela por metro cuadrado
    :cvar CM_2: Comisiones
    :cvar CM_3: centímetro
    :cvar CU: cuartillos de café
    :cvar D: día
    :cvar E_V: electronvolt
    :cvar F: farad
    :cvar F_M: farad por metro
    :cvar FA: fanega de café
    :cvar G: Gramo
    :cvar GAL: Galón
    :cvar GY: gray
    :cvar GY_S: gray por segundo
    :cvar H: hora
    :cvar H_1: henry
    :cvar H_M: henry por metro
    :cvar HZ: hertz
    :cvar I: Intereses
    :cvar J: Joule
    :cvar J_KG_K: joule por kilogramo kelvin
    :cvar J_MOL_K: joule por mol kelvin
    :cvar J_K: joule por kelvin
    :cvar J_KG: joule por kilogramo
    :cvar J_M: joule por metro cúbico
    :cvar J_MOL: joule por mol
    :cvar K: Kelvin
    :cvar KAT: katal
    :cvar KAT_M: katal por metro cúbico
    :cvar KG: Kilogramo
    :cvar KG_M: kilogramo por metro cúbico
    :cvar KM: Kilometro
    :cvar KW: kilovatios
    :cvar K_WH: Kilovatios por hora
    :cvar L: litro
    :cvar LM: lumen
    :cvar LN: pulgada
    :cvar LX: lux
    :cvar M: Metro
    :cvar M_S: metro por segundo
    :cvar M_S_1: metro por segundo cuadrado
    :cvar M_1: metro cuadrado
    :cvar M_2: metro cúbico
    :cvar MIN: minuto
    :cvar M_L: mililitro
    :cvar MM: Milímetro
    :cvar MOL: Mol
    :cvar MOL_M: mol por metro cúbico
    :cvar N: newton
    :cvar N_M: newton por metro
    :cvar N_M_1: newton metro
    :cvar NP: neper
    :cvar MASCULINE_ORDINAL_INDICATOR: grado
    :cvar OS: Otro tipo de servicio
    :cvar OTROS: Se debe indicar la descripción de la medida a utilizar
    :cvar OZ: Onzas
    :cvar PA: pascal
    :cvar PA_S: pascal segundo
    :cvar QQ: Quintal
    :cvar RAD: radián
    :cvar RAD_S: radián por segundo
    :cvar RAD_S_1: radián por segundo cuadrado
    :cvar S: Segundo
    :cvar S_1: siemens
    :cvar SP: Servicios Profesionales
    :cvar SPE: Servicios personales
    :cvar SR: estereorradián
    :cvar ST: Servicios técnicos
    :cvar SV: sievert
    :cvar T: tesla
    :cvar T_1: tonelada
    :cvar U: unidad de masa atómica unificada
    :cvar UA: unidad astronómica
    :cvar UNID: Unidad
    :cvar V: volt
    :cvar V_M: volt por metro
    :cvar W: Watt
    :cvar W_M_K: watt por metro kevin
    :cvar W_M_SR: watt por metro cuadrado estereorradián
    :cvar W_M: watt por metro cuadrado
    :cvar W_SR: watt por estereorradián
    :cvar WB: weber
    :cvar OHM_SIGN: ohm
    """

    VALUE_1 = "1"
    ACUTE_ACCENT = "´"
    ACUTE_ACCENT_ACUTE_ACCENT = "´´"
    C = "°C"
    VALUE_1_M = "1/m"
    A = "A"
    A_M = "A/m"
    A_M_1 = "A/m²"
    ACV = "Acv"
    AL = "Al"
    ALC = "Alc"
    B = "B"
    BQ = "Bq"
    C_1 = "C"
    C_KG = "C/kg"
    C_M = "C/m²"
    C_M_1 = "C/m³"
    CC = "Cc"
    CD = "Cd"
    CD_M = "cd/m²"
    CM_2 = "Cm"
    CM_3 = "cm"
    CU = "Cu"
    D = "D"
    E_V = "eV"
    F = "F"
    F_M = "F/m"
    FA = "Fa"
    G = "G"
    GAL = "Gal"
    GY = "Gy"
    GY_S = "Gy/s"
    H = "h"
    H_1 = "H"
    H_M = "H/m"
    HZ = "Hz"
    I = "I"
    J = "J"
    J_KG_K = "J/(kg·K)"
    J_MOL_K = "J/(mol·K)"
    J_K = "J/K"
    J_KG = "J/kg"
    J_M = "J/m³"
    J_MOL = "J/mol"
    K = "K"
    KAT = "Kat"
    KAT_M = "kat/m³"
    KG = "Kg"
    KG_M = "kg/m³"
    KM = "Km"
    KW = "Kw"
    K_WH = "kWh"
    L = "L"
    LM = "Lm"
    LN = "Ln"
    LX = "Lx"
    M = "M"
    M_S = "m/s"
    M_S_1 = "m/s²"
    M_1 = "m²"
    M_2 = "m³"
    MIN = "Min"
    M_L = "mL"
    MM = "Mm"
    MOL = "Mol"
    MOL_M = "mol/m³"
    N = "N"
    N_M = "N/m"
    N_M_1 = "N·m"
    NP = "Np"
    MASCULINE_ORDINAL_INDICATOR = "º"
    OS = "Os"
    OTROS = "Otros"
    OZ = "Oz"
    PA = "Pa"
    PA_S = "Pa·s"
    QQ = "Qq"
    RAD = "Rad"
    RAD_S = "rad/s"
    RAD_S_1 = "rad/s²"
    S = "S"
    S_1 = "s"
    SP = "Sp"
    SPE = "Spe"
    SR = "Sr"
    ST = "St"
    SV = "Sv"
    T = "t"
    T_1 = "T"
    U = "U"
    UA = "Ua"
    UNID = "Unid"
    V = "V"
    V_M = "V/m"
    W = "W"
    W_M_K = "W/(m·K)"
    W_M_SR = "W/(m²·sr)"
    W_M = "W/m²"
    W_SR = "W/sr"
    WB = "Wb"
    OHM_SIGN = "Ω"


@dataclass
class CodigoMonedaType:
    """
    :ivar codigo_moneda: Código de la moneda
    :ivar tipo_cambio: Tipo de cambio
    """

    codigo_moneda: Optional[CodigoMonedaTypeCodigoMoneda] = field(
        default=None,
        metadata={
            "name": "CodigoMoneda",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
        },
    )
    tipo_cambio: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "TipoCambio",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("9999999999999.99999"),
            "total_digits": 18,
            "fraction_digits": 5,
        },
    )


@dataclass
class CodigoType:
    """
    :ivar tipo: Será obligatorio para las líneas de detalle que utilicen
        uno de los códigos de producto/servicio de "surtidos" que estén
        habilitados en el CAByS. En el caso de la inclusión de paquetes,
        surtidos o combos, entendidos como la combinación de más de dos
        productos con diferentes códigos de producto/servicio, se debe
        seleccionar el código 03 "Código del producto asignado por la
        industria" de la nota 12 e incluir en el campo "código" el
        respectivo código "SKU", GTIN o equivalentes, con el que el
        paquete este identificado en la industria. Estos códigos deben
        ser verificables en los catálogos disponibles en la industria.
    :ivar codigo: Será obligatorio para las líneas de detalle que
        utilicen uno de los códigos de producto/servicio de "surtidos"
        que estén habilitados en el CAByS.
    """

    tipo: Optional[CodigoTypeTipo] = field(
        default=None,
        metadata={
            "name": "Tipo",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
        },
    )
    codigo: Optional[str] = field(
        default=None,
        metadata={
            "name": "Codigo",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "max_length": 20,
        },
    )


@dataclass
class DescuentoType:
    """
    :ivar monto_descuento: Monto de descuento concedido. Este campo será
        de condición obligatoria, cuando se indique un descuento, en el
        campo "Código del descuento"
    :ivar codigo_descuento: Este campo será de condición obligatoria,
        cuando se incluya información en el campo "monto de descuentos
        concedidos"
    :ivar codigo_descuento_otro: Será obligatorio en caso de utilizar el
        código 99 de "Otros" de la nota 20. Se debe describir
        puntualmente el descuento utilizado
    :ivar naturaleza_descuento: Naturaleza del descuento, que es
        obligatorio si existe descuento
    """

    monto_descuento: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "MontoDescuento",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("9999999999999.99999"),
            "total_digits": 18,
            "fraction_digits": 5,
        },
    )
    codigo_descuento: Optional[CodigoDescuentoType] = field(
        default=None,
        metadata={
            "name": "CodigoDescuento",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
        },
    )
    codigo_descuento_otro: Optional[str] = field(
        default=None,
        metadata={
            "name": "CodigoDescuentoOTRO",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "min_length": 5,
            "max_length": 100,
        },
    )
    naturaleza_descuento: Optional[str] = field(
        default=None,
        metadata={
            "name": "NaturalezaDescuento",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "min_length": 3,
            "max_length": 80,
        },
    )


@dataclass
class ExoneracionType:
    """
    :ivar tipo_documento_ex1: Tipo de documento de exoneración o
        autorización.
    :ivar tipo_documento_otro: Será obligatorio en caso de utilizar el
        código 99 de “Otros” de la nota 10.1. Se debe describir
        puntualmente el tipo de documento o autorización utilizado
    :ivar numero_documento: Número de documento de exoneración o
        autorización
    :ivar articulo: Número de artículo que establece la exoneración o
        autorización
    :ivar inciso: Número de inciso que establece la exoneración o
        autorización
    :ivar nombre_institucion: Nombre de la institución o dependencia que
        emitió la exoneración
    :ivar nombre_institucion_otros: Detalle Nombre de institución o
        dependencia que emitió la exoneración OTRO
    :ivar fecha_emision_ex: Fecha y hora de la emisión del documento de
        exoneración o autorización.
    :ivar tarifa_exonerada: Tarifa exonerada
    :ivar monto_exoneracion: Monto del impuesto exonerado
    """

    tipo_documento_ex1: Optional[TipoExoneracionType] = field(
        default=None,
        metadata={
            "name": "TipoDocumentoEX1",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
        },
    )
    tipo_documento_otro: Optional[str] = field(
        default=None,
        metadata={
            "name": "TipoDocumentoOTRO",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "min_length": 5,
            "max_length": 100,
        },
    )
    numero_documento: Optional[str] = field(
        default=None,
        metadata={
            "name": "NumeroDocumento",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "min_length": 3,
            "max_length": 40,
        },
    )
    articulo: Optional[int] = field(
        default=None,
        metadata={
            "name": "Articulo",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "total_digits": 6,
        },
    )
    inciso: Optional[int] = field(
        default=None,
        metadata={
            "name": "Inciso",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "total_digits": 6,
        },
    )
    nombre_institucion: Optional[ExoneracionTypeNombreInstitucion] = field(
        default=None,
        metadata={
            "name": "NombreInstitucion",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
        },
    )
    nombre_institucion_otros: Optional[str] = field(
        default=None,
        metadata={
            "name": "NombreInstitucionOtros",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "min_length": 5,
            "max_length": 160,
        },
    )
    fecha_emision_ex: Optional[XmlDateTime] = field(
        default=None,
        metadata={
            "name": "FechaEmisionEX",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
        },
    )
    tarifa_exonerada: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "TarifaExonerada",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "total_digits": 4,
            "fraction_digits": 2,
        },
    )
    monto_exoneracion: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "MontoExoneracion",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("9999999999999.99999"),
            "total_digits": 18,
            "fraction_digits": 5,
        },
    )


@dataclass
class IdentificacionType:
    """
    :ivar tipo: Tipo de identificación: 01 Cédula Física, 02 Cédula
        Jurídica, 03 DIMEX, 04 NITE, 05 Extranjero No Domiciliado, 06 No
        Contribuyente
    :ivar numero: Número de identificación, el contribuyente debe estar
        inscrito ante la Administración Tributaria
    """

    tipo: Optional[IdentificacionTypeTipo] = field(
        default=None,
        metadata={
            "name": "Tipo",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
        },
    )
    numero: Optional[str] = field(
        default=None,
        metadata={
            "name": "Numero",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "max_length": 20,
        },
    )


@dataclass
class EmisorType:
    """
    :ivar nombre: Nombre o razon social
    :ivar identificacion:
    :ivar registrofiscal8707: Campo condicional. Se convierte en
        carácter obligatorio cuando se estén facturando códigosCAByS de
        bebidas alcohólicas según la Ley 8707. Contiene los datos del
        número de registro de bebidas alcohólicas, suministrado por la
        Dirección General de Aduanas
    :ivar nombre_comercial: En caso de que se cuente con nombre
        comercial debe indicarse
    :ivar ubicacion:
    :ivar telefono:
    :ivar correo_electronico: Debe cumplir con la siguiente estructura:
        \\s*\\w+([-+.']\\w+)*@\\w+([-.]\\w+)*\\.\\w+([-.]\\w+)*\\s*
    """

    nombre: Optional[str] = field(
        default=None,
        metadata={
            "name": "Nombre",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "min_length": 5,
            "max_length": 100,
        },
    )
    identificacion: Optional[IdentificacionType] = field(
        default=None,
        metadata={
            "name": "Identificacion",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
        },
    )
    registrofiscal8707: Optional[str] = field(
        default=None,
        metadata={
            "name": "Registrofiscal8707",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "max_length": 12,
        },
    )
    nombre_comercial: Optional[str] = field(
        default=None,
        metadata={
            "name": "NombreComercial",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "min_length": 3,
            "max_length": 80,
        },
    )
    ubicacion: Optional[UbicacionType] = field(
        default=None,
        metadata={
            "name": "Ubicacion",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
        },
    )
    telefono: Optional[TelefonoType] = field(
        default=None,
        metadata={
            "name": "Telefono",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "nillable": True,
        },
    )
    correo_electronico: List[str] = field(
        default_factory=list,
        metadata={
            "name": "CorreoElectronico",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "min_occurs": 1,
            "max_occurs": 4,
            "max_length": 160,
        },
    )


@dataclass
class ImpuestoType:
    """
    :ivar codigo: Código del impuesto: 01 Impuesto al valor agregado, 02
        Impuesto Selectivo de Consumo, 03 Impuesto único a los
        combustivos, 04 Impuesto específico de bebidas alcohólicas, 05
        Impuesto específico sobre las bebidas envasadas sin contenido
        alcohólico y jabones de tocador, 06 Impuesto a los productos de
        tabaco, 07 IVA (cálculo especial), 08 IVA Regimen de Bienes
        Usados (Factor), 12 Impuesto Especifico al cemento, 99 Otros
    :ivar codigo_impuesto_otro: Será obligatorio en caso de utilizar el
        código 99 de “Otros” de la nota 8. Se debe describir
        puntualmente el impuesto utilizado
    :ivar codigo_tarifa_iva: En el caso que se utilice el nodo “Detalle
        de productos del surtido, paquetes o combos”, no se deberá
        utilizar este campo, ya que el impuesto se calcula como la suma
        de los montos de impuestos individuales de las líneas de detalle
        de los componentes del surtido que se deben incluir en estos
        casos. La eventual validación de la consistencia de los
        impuestos calculados y aplicación de tarifas se hará sobre las
        líneas individuales de detalle.
    :ivar tarifa: En el caso que se utilice el nodo “Detalle de
        productos del surtido, paquetes o combos”, no se deberá utilizar
        este campo, ya que el impuesto se calcula como la suma de los
        montos de impuestos individuales de las líneas de detalle de
        componentes del surtido que se deben incluir en estos casos. La
        eventual validación de la consistencia de los impuestos
        calculados y aplicación de tarifas se hará sobre las líneas
        individuales de detalle.
    :ivar factor_calculo_iva: Este campo es de condición obligatoria,
        cuando el producto/servicio posea un factor para su cálculo.
        Cuando en el código de impuesto se defina IVA Bienes Usados se
        deberá utilizar este campo con el factor establecido por el
        Ministerio de Hacienda
    :ivar datos_impuesto_especifico: Tipo complejo con el detalle para
        calcular impuestos específicos no tarifarios. Este campo es de
        condición obligatoria, cuando se utilicen los códigos de
        impuesto 03, 04, 05, 06 de la nota 8 y agrupará los campos
        requeridos para el cálculo de estos impuestos
    :ivar monto: Monto del impuesto
    :ivar exoneracion:
    """

    codigo: Optional[CodigoImpuestoType] = field(
        default=None,
        metadata={
            "name": "Codigo",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
        },
    )
    codigo_impuesto_otro: Optional[str] = field(
        default=None,
        metadata={
            "name": "CodigoImpuestoOTRO",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "min_length": 5,
            "max_length": 100,
        },
    )
    codigo_tarifa_iva: Optional[CodigoTarifaIvatype] = field(
        default=None,
        metadata={
            "name": "CodigoTarifaIVA",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
        },
    )
    tarifa: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "Tarifa",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "total_digits": 4,
            "fraction_digits": 2,
        },
    )
    factor_calculo_iva: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "FactorCalculoIVA",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "total_digits": 5,
            "fraction_digits": 4,
        },
    )
    datos_impuesto_especifico: Optional[
        "ImpuestoType.DatosImpuestoEspecifico"
    ] = field(
        default=None,
        metadata={
            "name": "DatosImpuestoEspecifico",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
        },
    )
    monto: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "Monto",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("9999999999999.99999"),
            "total_digits": 18,
            "fraction_digits": 5,
        },
    )
    exoneracion: Optional[ExoneracionType] = field(
        default=None,
        metadata={
            "name": "Exoneracion",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
        },
    )

    @dataclass
    class DatosImpuestoEspecifico:
        """
        :ivar cantidad_unidad_medida: En el caso que se utilice el nodo
            “Detalle de productos del surtido, paquetes o combos”, no se
            deberá utilizar este campo, para los códigos de impuesto 04,
            05, 06 de la nota 8, ya que el impuesto se calcula como la
            suma de los montos de impuestos individuales de las líneas
            de detalle de componentes del surtido que se deben incluir
            en estos casos
        :ivar porcentaje: Este campo es de condición obligatoria, cuando
            se utilice el código de impuesto 04 de la nota 8
        :ivar proporcion: Este campo es de condición obligatoria, cuando
            se utilice el código de impuesto 04 de la nota 8 Este campo
            se obtiene de multiplicar la “Cantidad de la unidad de
            medida a utilizar” por el “Porcentaje”
        :ivar volumen_unidad_consumo: Este campo es de condición
            obligatoria, cuando se utilice el código de impuesto 05 de
            la nota 8
        :ivar impuesto_unidad: Este campo es de condición obligatoria,
            cuando se utilicen los códigos de impuesto 03, 04, 05 y 06
            de la nota 8
        """

        cantidad_unidad_medida: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "CantidadUnidadMedida",
                "type": "Element",
                "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
                "required": True,
                "total_digits": 7,
                "fraction_digits": 2,
            },
        )
        porcentaje: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "Porcentaje",
                "type": "Element",
                "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
                "total_digits": 4,
                "fraction_digits": 2,
            },
        )
        proporcion: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "Proporcion",
                "type": "Element",
                "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
                "total_digits": 10,
                "fraction_digits": 5,
            },
        )
        volumen_unidad_consumo: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "VolumenUnidadConsumo",
                "type": "Element",
                "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
                "total_digits": 7,
                "fraction_digits": 2,
            },
        )
        impuesto_unidad: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "ImpuestoUnidad",
                "type": "Element",
                "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
                "required": True,
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )


@dataclass
class OtrosCargosType:
    """
    :ivar tipo_documento_oc: Se verificará el cumplimiento de la nota
        16. Además, cuando se seleccione el código 04, 08, 09 y 10 de la
        nota 16 en “Tipo de documento otros cargos” y no se cuente con
        una línea de servicio o producto, no es obligatorio usar el nodo
        “Detalle de la mercancía o servicio prestado”.
    :ivar tipo_documento_otros: Será obligatorio en caso de utilizar el
        código 99 de “Otros” de la nota 16. Se debe describir
        puntualmente el tipo de documento utilizado
    :ivar identificacion_tercero:
    :ivar nombre_tercero: Nombre o razón social del receptor
    :ivar detalle: Detalle de otros cargos
    :ivar porcentaje_oc: En el caso que el cargo posea un porcentaje o
        monto para su cálculo se debe de indicar el mismo
    :ivar monto_cargo: Monto del cargo
    """

    tipo_documento_oc: Optional[TipoDocOtrosCargosType] = field(
        default=None,
        metadata={
            "name": "TipoDocumentoOC",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
        },
    )
    tipo_documento_otros: Optional[str] = field(
        default=None,
        metadata={
            "name": "TipoDocumentoOTROS",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "min_length": 5,
            "max_length": 100,
        },
    )
    identificacion_tercero: Optional[IdentificacionType] = field(
        default=None,
        metadata={
            "name": "IdentificacionTercero",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
        },
    )
    nombre_tercero: Optional[str] = field(
        default=None,
        metadata={
            "name": "NombreTercero",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "min_length": 5,
            "max_length": 100,
        },
    )
    detalle: Optional[str] = field(
        default=None,
        metadata={
            "name": "Detalle",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "max_length": 160,
        },
    )
    porcentaje_oc: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "PorcentajeOC",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "min_inclusive": Decimal("0"),
            "total_digits": 9,
            "fraction_digits": 5,
        },
    )
    monto_cargo: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "MontoCargo",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("9999999999999.99999"),
            "total_digits": 18,
            "fraction_digits": 5,
        },
    )


@dataclass
class ReceptorType:
    """
    :ivar nombre: Nombre o razon social
    :ivar identificacion:
    :ivar nombre_comercial: En caso de que se cuente con nombre
        comercial debe indicarse
    :ivar ubicacion:
    :ivar otras_senas_extranjero: Campo para incluir la direccion del
        extranjero, en caso de requerirse.
    :ivar telefono:
    :ivar correo_electronico: Este campo será de condición obligatoria,
        cuando el cliente lo requiera. Debe cumplir con la siguiente
        estructura:
        \\s*\\w+([-+.']\\w+)*@\\w+([-.]\\w+)*\\.\\w+([-.]\\w+)*\\s*
    """

    nombre: Optional[str] = field(
        default=None,
        metadata={
            "name": "Nombre",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
            "min_length": 3,
            "max_length": 100,
        },
    )
    identificacion: Optional[IdentificacionType] = field(
        default=None,
        metadata={
            "name": "Identificacion",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "required": True,
        },
    )
    nombre_comercial: Optional[str] = field(
        default=None,
        metadata={
            "name": "NombreComercial",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "min_length": 3,
            "max_length": 80,
        },
    )
    ubicacion: Optional[UbicacionType] = field(
        default=None,
        metadata={
            "name": "Ubicacion",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
        },
    )
    otras_senas_extranjero: Optional[str] = field(
        default=None,
        metadata={
            "name": "OtrasSenasExtranjero",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "min_length": 5,
            "max_length": 300,
        },
    )
    telefono: Optional[TelefonoType] = field(
        default=None,
        metadata={
            "name": "Telefono",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
        },
    )
    correo_electronico: Optional[str] = field(
        default=None,
        metadata={
            "name": "CorreoElectronico",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica",
            "max_length": 160,
        },
    )


@dataclass
class FacturaElectronica:
    """
    Elemento Raiz de la Facturacion Electrónica.

    :ivar clave: Corresponde a la clave del comprobante. Es un campo
        fijo de cincuenta posiciones y se tiene que utilizar para la
        consulta del código QR
    :ivar proveedor_sistemas: Se debe indicar el número de cedula de
        identificación del proveedor de sistemas que esté utilizando
        para la emisión de comprobantes electrónicos
    :ivar codigo_actividad_emisor: Se debe de indicar el código de la
        actividad económica inscrita a la cual corresponde el
        comprobante que se está generando
    :ivar codigo_actividad_receptor: Se debe de indicar el código de la
        actividad económica inscrita del receptor a la cual corresponden
        los bienes o servicios que se le están facturando al receptor en
        caso de ser requerido para un crédito o un gasto deducible.
    :ivar numero_consecutivo: Numeración consecutiva del comprobante
    :ivar fecha_emision:
    :ivar emisor: Emisor del documento
    :ivar receptor: Receptor del documento
    :ivar condicion_venta: Condiciones de la venta: 01 Contado, 02
        Crédito, 03 Consignación, 04 Apartado, 05 Arrendamiento con
        opción de compra, 06 Arrendamiento en función financiera, 07
        Cobro a favor de un tercero, 08 servicxios prestados al estado a
        credito, 09 pago del servicio prestado al estado,10 venta a
        crédito hasta 90 dias,11 pago de venta a crédito en IVA hasta 90
        dias, 99 Otros
    :ivar condicion_venta_otros: Será obligatorio en caso de utilizar el
        código 99 de "Otros" de la nota 5. Se debe describir
        puntualmente la condición de la venta utilizada.
    :ivar plazo_credito: Plazo del crédito, es obligatorio cuando la
        venta del producto o prestación del servicio sea a crédito
    :ivar detalle_servicio: Detalle del Servicio, Mercancía u otro
    :ivar otros_cargos: Información sobre otros cargos
    :ivar resumen_factura:
    :ivar informacion_referencia:
    :ivar otros:
    :ivar signature:
    """

    class Meta:
        namespace = "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.4/facturaElectronica"

    clave: Optional[str] = field(
        default=None,
        metadata={
            "name": "Clave",
            "type": "Element",
            "required": True,
            "pattern": r"\d{50,50}",
        },
    )
    proveedor_sistemas: Optional[str] = field(
        default=None,
        metadata={
            "name": "ProveedorSistemas",
            "type": "Element",
            "required": True,
            "max_length": 20,
        },
    )
    codigo_actividad_emisor: Optional[str] = field(
        default=None,
        metadata={
            "name": "CodigoActividadEmisor",
            "type": "Element",
            "required": True,
            "min_length": 6,
            "max_length": 6,
        },
    )
    codigo_actividad_receptor: Optional[str] = field(
        default=None,
        metadata={
            "name": "CodigoActividadReceptor",
            "type": "Element",
            "min_length": 6,
            "max_length": 6,
        },
    )
    numero_consecutivo: Optional[str] = field(
        default=None,
        metadata={
            "name": "NumeroConsecutivo",
            "type": "Element",
            "required": True,
            "pattern": r"\d{20,20}",
        },
    )
    fecha_emision: Optional[XmlDateTime] = field(
        default=None,
        metadata={
            "name": "FechaEmision",
            "type": "Element",
            "required": True,
        },
    )
    emisor: Optional[EmisorType] = field(
        default=None,
        metadata={
            "name": "Emisor",
            "type": "Element",
            "required": True,
        },
    )
    receptor: Optional[ReceptorType] = field(
        default=None,
        metadata={
            "name": "Receptor",
            "type": "Element",
            "required": True,
        },
    )
    condicion_venta: Optional[FacturaElectronicaCondicionVenta] = field(
        default=None,
        metadata={
            "name": "CondicionVenta",
            "type": "Element",
            "required": True,
        },
    )
    condicion_venta_otros: Optional[str] = field(
        default=None,
        metadata={
            "name": "CondicionVentaOtros",
            "type": "Element",
            "min_length": 5,
            "max_length": 100,
        },
    )
    plazo_credito: Optional[int] = field(
        default=None,
        metadata={
            "name": "PlazoCredito",
            "type": "Element",
            "total_digits": 5,
        },
    )
    detalle_servicio: Optional["FacturaElectronica.DetalleServicio"] = field(
        default=None,
        metadata={
            "name": "DetalleServicio",
            "type": "Element",
        },
    )
    otros_cargos: List[OtrosCargosType] = field(
        default_factory=list,
        metadata={
            "name": "OtrosCargos",
            "type": "Element",
            "max_occurs": 15,
        },
    )
    resumen_factura: Optional["FacturaElectronica.ResumenFactura"] = field(
        default=None,
        metadata={
            "name": "ResumenFactura",
            "type": "Element",
            "required": True,
        },
    )
    informacion_referencia: List[
        "FacturaElectronica.InformacionReferencia"
    ] = field(
        default_factory=list,
        metadata={
            "name": "InformacionReferencia",
            "type": "Element",
            "max_occurs": 10,
        },
    )
    otros: Optional["FacturaElectronica.Otros"] = field(
        default=None,
        metadata={
            "name": "Otros",
            "type": "Element",
        },
    )
    signature: List[str] = field(
        default_factory=list,
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "http://www.w3.org/2000/09/xmldsig#",
            "min_occurs": 1,
            "max_occurs": 5,
        },
    )

    @dataclass
    class DetalleServicio:
        """
        :ivar linea_detalle: Cada línea del detalle de la mercancia o
            servicio prestado.
        """

        linea_detalle: List[
            "FacturaElectronica.DetalleServicio.LineaDetalle"
        ] = field(
            default_factory=list,
            metadata={
                "name": "LineaDetalle",
                "type": "Element",
                "min_occurs": 1,
                "max_occurs": 1000,
            },
        )

        @dataclass
        class LineaDetalle:
            """
            :ivar numero_linea: Número de línea del detalle
            :ivar codigo_cabys: Código de Producto/servicio
            :ivar codigo_comercial:
            :ivar cantidad: Cantidad
            :ivar unidad_medida: Unidad de medida
            :ivar tipo_transaccion: Este campo se utilizará para
                identificar el tipo de transacción que se realizará.
            :ivar unidad_medida_comercial: Unidad de medida comercial
            :ivar detalle: Detalle de la mercancia transferida o
                servicio prestado
            :ivar numero_vino_serie: Número de VIN o Serie del medio de
                transporte
            :ivar registro_medicamento: Se refiere al respectivo número
                de registro del Ministerio de Salud
            :ivar forma_farmaceutica: Código de la presentación del
                medicamento.
            :ivar detalle_surtido: Tipo complejo que representa cada
                línea del detalle de los componentes de un surtido,
                paquete o combinación de productos. Se debe utilizar
                exclusivamente cuando en la línea de detalle se está
                facturando un paquete, surtido o combo, entendido como
                la combinación de más de dos productos con diferentes
                códigos de producto/servicio.
            :ivar precio_unitario: Precio Unitario
            :ivar monto_total: Se obtiene de multiplicar el campo
                cantidad por el campo precio unitario
            :ivar descuento:
            :ivar sub_total: Se obtiene de la resta del campo monto
                total menos monto de descuento concedido
            :ivar ivacobrado_fabrica: En este campo se indicará si el
                Impuesto al Valor Agregado fue cobrado a nivel de
                fábrica, por lo que deberá ser utilizado únicamente por
                los obligados tributarios a realizar el pago de esta
                forma. Se convierte en obligatorio cuando el IVA se
                cobra o se cobró a nivel de fábrica. Al hacer uso del
                presente campo el producto se entenderá exento para el
                código 02, por lo cual no deberá llenar el subnodo de
                impuestos para el cálculo del IVA. Para el código 01 el
                emisor puede separar los impuestos que está cobrando en
                la fábrica.
            :ivar base_imponible: Este campo será de condición
                obligatoria, cuando el producto/ servicio este gravado
                con algún impuesto. Se obtiene de la suma entre el campo
                "Subtotal", más el impuesto selectivo de consumo (02),
                el Impuesto específico de Bebidas Alcohólicas (04), el
                Impuesto Específico sobre las bebidas envasadas sin
                contenido alcohólico y jabones de tocador (05) y el
                impuesto al cemento (12), cuando corresponda. Este campo
                se podrá editar cuando se seleccione en el campo "IVA
                cobrado a nivel de fábrica" el Código 01 o en el campo
                de "Código del impuesto" el código 07.
            :ivar impuesto: Cuando el producto o servicio este gravado
                con algún impuesto se debe indicar cada uno de ellos.
            :ivar impuesto_asumido_emisor_fabrica: Impuestos Asumidos
                por el Emisor o cobrado a Nivel de Fábrica
            :ivar impuesto_neto: Este monto se obtiene al restar el
                campo “Monto del Impuesto” menos “Monto del Impuesto
                Exonerado” o el campo “Impuestos Asumidos por el Emisor
                o cobrado a Nivel de Fábrica” cuando corresponda
            :ivar monto_total_linea: Se calcula de la siguiente manera:
                se obtiene de la sumatoria de los campos “Subtotal”,
                “Impuesto Neto”.
            """

            numero_linea: Optional[int] = field(
                default=None,
                metadata={
                    "name": "NumeroLinea",
                    "type": "Element",
                    "required": True,
                    "min_inclusive": 1,
                    "max_inclusive": 1000,
                },
            )
            codigo_cabys: Optional[str] = field(
                default=None,
                metadata={
                    "name": "CodigoCABYS",
                    "type": "Element",
                    "required": True,
                    "min_length": 13,
                    "max_length": 13,
                },
            )
            codigo_comercial: List[CodigoType] = field(
                default_factory=list,
                metadata={
                    "name": "CodigoComercial",
                    "type": "Element",
                    "max_occurs": 5,
                },
            )
            cantidad: Optional[Decimal] = field(
                default=None,
                metadata={
                    "name": "Cantidad",
                    "type": "Element",
                    "required": True,
                    "total_digits": 16,
                    "fraction_digits": 3,
                },
            )
            unidad_medida: Optional[UnidadMedidaType] = field(
                default=None,
                metadata={
                    "name": "UnidadMedida",
                    "type": "Element",
                    "required": True,
                },
            )
            tipo_transaccion: Optional[TipoTransaccionType] = field(
                default=None,
                metadata={
                    "name": "TipoTransaccion",
                    "type": "Element",
                },
            )
            unidad_medida_comercial: Optional[str] = field(
                default=None,
                metadata={
                    "name": "UnidadMedidaComercial",
                    "type": "Element",
                    "max_length": 20,
                },
            )
            detalle: Optional[str] = field(
                default=None,
                metadata={
                    "name": "Detalle",
                    "type": "Element",
                    "required": True,
                    "min_length": 3,
                    "max_length": 200,
                },
            )
            numero_vino_serie: List[str] = field(
                default_factory=list,
                metadata={
                    "name": "NumeroVINoSerie",
                    "type": "Element",
                    "max_occurs": 1000,
                    "max_length": 17,
                },
            )
            registro_medicamento: Optional[str] = field(
                default=None,
                metadata={
                    "name": "RegistroMedicamento",
                    "type": "Element",
                    "max_length": 100,
                },
            )
            forma_farmaceutica: Optional[str] = field(
                default=None,
                metadata={
                    "name": "FormaFarmaceutica",
                    "type": "Element",
                    "max_length": 3,
                },
            )
            detalle_surtido: Optional[
                "FacturaElectronica.DetalleServicio.LineaDetalle.DetalleSurtido"
            ] = field(
                default=None,
                metadata={
                    "name": "DetalleSurtido",
                    "type": "Element",
                },
            )
            precio_unitario: Optional[Decimal] = field(
                default=None,
                metadata={
                    "name": "PrecioUnitario",
                    "type": "Element",
                    "required": True,
                    "min_inclusive": Decimal("0"),
                    "max_inclusive": Decimal("9999999999999.99999"),
                    "total_digits": 18,
                    "fraction_digits": 5,
                },
            )
            monto_total: Optional[Decimal] = field(
                default=None,
                metadata={
                    "name": "MontoTotal",
                    "type": "Element",
                    "required": True,
                    "min_inclusive": Decimal("0"),
                    "max_inclusive": Decimal("9999999999999.99999"),
                    "total_digits": 18,
                    "fraction_digits": 5,
                },
            )
            descuento: List[DescuentoType] = field(
                default_factory=list,
                metadata={
                    "name": "Descuento",
                    "type": "Element",
                    "max_occurs": 5,
                },
            )
            sub_total: Optional[Decimal] = field(
                default=None,
                metadata={
                    "name": "SubTotal",
                    "type": "Element",
                    "required": True,
                    "min_inclusive": Decimal("0"),
                    "max_inclusive": Decimal("9999999999999.99999"),
                    "total_digits": 18,
                    "fraction_digits": 5,
                },
            )
            ivacobrado_fabrica: Optional[LineaDetalleIvacobradoFabrica] = (
                field(
                    default=None,
                    metadata={
                        "name": "IVACobradoFabrica",
                        "type": "Element",
                    },
                )
            )
            base_imponible: Optional[Decimal] = field(
                default=None,
                metadata={
                    "name": "BaseImponible",
                    "type": "Element",
                    "required": True,
                    "min_inclusive": Decimal("0"),
                    "max_inclusive": Decimal("9999999999999.99999"),
                    "total_digits": 18,
                    "fraction_digits": 5,
                },
            )
            impuesto: List[ImpuestoType] = field(
                default_factory=list,
                metadata={
                    "name": "Impuesto",
                    "type": "Element",
                    "min_occurs": 1,
                    "max_occurs": 1000,
                },
            )
            impuesto_asumido_emisor_fabrica: Optional[Decimal] = field(
                default=None,
                metadata={
                    "name": "ImpuestoAsumidoEmisorFabrica",
                    "type": "Element",
                    "required": True,
                    "min_inclusive": Decimal("0"),
                    "max_inclusive": Decimal("9999999999999.99999"),
                    "total_digits": 18,
                    "fraction_digits": 5,
                },
            )
            impuesto_neto: Optional[Decimal] = field(
                default=None,
                metadata={
                    "name": "ImpuestoNeto",
                    "type": "Element",
                    "required": True,
                    "min_inclusive": Decimal("0"),
                    "max_inclusive": Decimal("9999999999999.99999"),
                    "total_digits": 18,
                    "fraction_digits": 5,
                },
            )
            monto_total_linea: Optional[Decimal] = field(
                default=None,
                metadata={
                    "name": "MontoTotalLinea",
                    "type": "Element",
                    "required": True,
                    "min_inclusive": Decimal("0"),
                    "max_inclusive": Decimal("9999999999999.99999"),
                    "total_digits": 18,
                    "fraction_digits": 5,
                },
            )

            @dataclass
            class DetalleSurtido:
                """
                :ivar linea_detalle_surtido: Tipo complejo que
                    representa cada línea del detalle del surtido
                """

                linea_detalle_surtido: List[
                    "FacturaElectronica.DetalleServicio.LineaDetalle.DetalleSurtido.LineaDetalleSurtido"
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "LineaDetalleSurtido",
                        "type": "Element",
                        "min_occurs": 1,
                        "max_occurs": 20,
                    },
                )

                @dataclass
                class LineaDetalleSurtido:
                    """
                    :ivar codigo_cabyssurtido: Código de Producto
                        /Servicio componente de Surtido
                    :ivar codigo_comercial_surtido:
                    :ivar cantidad_surtido: Es un número decimal
                        compuesto por 13 enteros y 3 decimales.
                    :ivar unidad_medida_surtido:
                    :ivar unidad_medida_comercial_surtido: Nodo
                        utilizado para indicar una unidad de medida que
                        nace del propio giro comercial del
                        establecimiento, no es una cantidad
                        estandarizada de una determinada magnitud
                        física, definida y adoptada por convención o por
                        ley ejemplo: "1 Tarima"
                    :ivar detalle_surtido: Detalle de la mercancía
                        transferida o servicio prestado incluido en el
                        surtido
                    :ivar precio_unitario_surtido:
                    :ivar monto_total_surtido: Se obtiene de la
                        multiplicación del campo "Cantidad componente de
                        surtido" por el campo "Precio unitario
                        componente de surtido".
                    :ivar descuento_surtido: Se puede incluir un máximo
                        de 5 repeticiones de descuentos, cada descuento
                        adicional se calcula sobre la base menos el
                        descuento anterior.
                    :ivar sub_total_surtido: Se obtiene de la resta del
                        campo "Monto total componente surtido" menos
                        "Monto de descuentos concedidos al componente de
                        surtido"
                    :ivar ivacobrado_fabrica_surtido: En este campo se
                        indicará si el Impuesto al Valor Agregado fue
                        cobrado a nivel de fábrica, por lo que deberá
                        ser utilizado únicamente por los obligados
                        tributarios a realizar el pago de esta forma. Se
                        convierte en obligatorio cuando el IVA se cobra
                        o se cobró a nivel de fábrica. Al hacer uso del
                        presente campo el producto se entenderá exento
                        para el código 02, por lo cual no deberá llenar
                        el subnodo de impuestos para el cálculo del IVA.
                        ▪Para el código 01 el emisor puede separar los
                        impuestos que está cobrando en la fábrica.
                    :ivar base_imponible_surtido: Este campo será de
                        condición obligatoria, cuando el producto este
                        gravado con algún impuesto. Se obtiene de la
                        suma entre el campo "Subtotal componente del
                        surtido", más el impuesto selectivo de consumo
                        (02), el Impuesto específico de Bebidas
                        Alcohólicas (04) y el Impuesto Específico sobre
                        las bebidas envasadas sin contenido alcohólico y
                        jabones de tocador (05), cuando corresponda.
                        Este campo se podrá editar cuando se seleccione
                        en el campo "IVA cobrado a nivel de fábrica" el
                        Código 01 o en el campo de "Código del impuesto"
                        el código 07. Validación: En caso de utilizarse
                        el código 01, en el campo de IVA cobrado a nivel
                        de fábrica, se verificará que este campo se
                        encuentre en el comprobante, caso contrario se
                        rechazará. Además, se deberá incluir un valor
                        mayor a "cero".
                    :ivar impuesto_surtido:
                    """

                    codigo_cabyssurtido: Optional[str] = field(
                        default=None,
                        metadata={
                            "name": "CodigoCABYSSurtido",
                            "type": "Element",
                            "required": True,
                            "min_length": 13,
                            "max_length": 13,
                        },
                    )
                    codigo_comercial_surtido: List[
                        "FacturaElectronica.DetalleServicio.LineaDetalle.DetalleSurtido.LineaDetalleSurtido.CodigoComercialSurtido"
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "CodigoComercialSurtido",
                            "type": "Element",
                            "max_occurs": 5,
                        },
                    )
                    cantidad_surtido: Optional[Decimal] = field(
                        default=None,
                        metadata={
                            "name": "CantidadSurtido",
                            "type": "Element",
                            "required": True,
                            "min_inclusive": Decimal("0"),
                            "total_digits": 16,
                            "fraction_digits": 3,
                        },
                    )
                    unidad_medida_surtido: Optional[UnidadMedidaType] = field(
                        default=None,
                        metadata={
                            "name": "UnidadMedidaSurtido",
                            "type": "Element",
                            "required": True,
                        },
                    )
                    unidad_medida_comercial_surtido: Optional[str] = field(
                        default=None,
                        metadata={
                            "name": "UnidadMedidaComercialSurtido",
                            "type": "Element",
                            "max_length": 20,
                        },
                    )
                    detalle_surtido: Optional[str] = field(
                        default=None,
                        metadata={
                            "name": "DetalleSurtido",
                            "type": "Element",
                            "required": True,
                            "min_length": 3,
                            "max_length": 200,
                        },
                    )
                    precio_unitario_surtido: Optional[Decimal] = field(
                        default=None,
                        metadata={
                            "name": "PrecioUnitarioSurtido",
                            "type": "Element",
                            "required": True,
                            "min_inclusive": Decimal("0"),
                            "max_inclusive": Decimal("9999999999999.99999"),
                            "total_digits": 18,
                            "fraction_digits": 5,
                        },
                    )
                    monto_total_surtido: Optional[Decimal] = field(
                        default=None,
                        metadata={
                            "name": "MontoTotalSurtido",
                            "type": "Element",
                            "required": True,
                            "min_inclusive": Decimal("0"),
                            "max_inclusive": Decimal("9999999999999.99999"),
                            "total_digits": 18,
                            "fraction_digits": 5,
                        },
                    )
                    descuento_surtido: List[
                        "FacturaElectronica.DetalleServicio.LineaDetalle.DetalleSurtido.LineaDetalleSurtido.DescuentoSurtido"
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "DescuentoSurtido",
                            "type": "Element",
                            "max_occurs": 5,
                        },
                    )
                    sub_total_surtido: Optional[Decimal] = field(
                        default=None,
                        metadata={
                            "name": "SubTotalSurtido",
                            "type": "Element",
                            "required": True,
                            "min_inclusive": Decimal("0"),
                            "max_inclusive": Decimal("9999999999999.99999"),
                            "total_digits": 18,
                            "fraction_digits": 5,
                        },
                    )
                    ivacobrado_fabrica_surtido: Optional[
                        LineaDetalleSurtidoIvacobradoFabricaSurtido
                    ] = field(
                        default=None,
                        metadata={
                            "name": "IVACobradoFabricaSurtido",
                            "type": "Element",
                        },
                    )
                    base_imponible_surtido: Optional[Decimal] = field(
                        default=None,
                        metadata={
                            "name": "BaseImponibleSurtido",
                            "type": "Element",
                            "required": True,
                            "min_inclusive": Decimal("0"),
                            "max_inclusive": Decimal("9999999999999.99999"),
                            "total_digits": 18,
                            "fraction_digits": 5,
                        },
                    )
                    impuesto_surtido: List[
                        "FacturaElectronica.DetalleServicio.LineaDetalle.DetalleSurtido.LineaDetalleSurtido.ImpuestoSurtido"
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "ImpuestoSurtido",
                            "type": "Element",
                            "min_occurs": 1,
                            "max_occurs": 1000,
                        },
                    )

                    @dataclass
                    class CodigoComercialSurtido:
                        tipo_surtido: Optional[
                            CodigoComercialSurtidoTipoSurtido
                        ] = field(
                            default=None,
                            metadata={
                                "name": "TipoSurtido",
                                "type": "Element",
                                "required": True,
                                "length": 2,
                            },
                        )
                        codigo_surtido: Optional[str] = field(
                            default=None,
                            metadata={
                                "name": "CodigoSurtido",
                                "type": "Element",
                                "required": True,
                                "min_length": 1,
                                "max_length": 20,
                            },
                        )

                    @dataclass
                    class DescuentoSurtido:
                        """
                        :ivar monto_descuento_surtido: Validación: Se
                            deberá incluir un valor igual o menor al del
                            "Monto total componente surtido"
                        :ivar codigo_descuento_surtido: Este campo será
                            de condición obligatoria, cuando se incluya
                            información en el campo "Monto de descuentos
                            concedidos al componente de surtido
                        :ivar descuento_surtido_otros: Este campo será
                            de condición obligatoria, cuando se utilice
                            el código 99 de la Nota 20 Validación: En
                            caso de utilizarse el código 99, se
                            verificará que este campo se encuentre en el
                            comprobante, caso contrario se rechazará.
                            Además, deberá contener mínimo 3 caracteres
                            y un máximo de 80
                        """

                        monto_descuento_surtido: Optional[Decimal] = field(
                            default=None,
                            metadata={
                                "name": "MontoDescuentoSurtido",
                                "type": "Element",
                                "required": True,
                                "min_inclusive": Decimal("0"),
                                "max_inclusive": Decimal(
                                    "9999999999999.99999"
                                ),
                                "total_digits": 18,
                                "fraction_digits": 5,
                            },
                        )
                        codigo_descuento_surtido: Optional[
                            CodigoDescuentoType
                        ] = field(
                            default=None,
                            metadata={
                                "name": "CodigoDescuentoSurtido",
                                "type": "Element",
                                "required": True,
                            },
                        )
                        descuento_surtido_otros: Optional[str] = field(
                            default=None,
                            metadata={
                                "name": "DescuentoSurtidoOtros",
                                "type": "Element",
                                "min_length": 3,
                                "max_length": 80,
                            },
                        )

                    @dataclass
                    class ImpuestoSurtido:
                        """
                        :ivar codigo_impuesto_surtido: Ver nota 8. Es un
                            campo fijo de dos posiciones. Al utilizar el
                            código de Naturaleza del Descuento 01
                            correspondiente a "Regalías" o 03 de
                            "Bonificaciones" y el código de impuesto 01,
                            se debe utilizar para el cálculo del
                            impuesto el campo denominado "Monto total
                            componente de surtido" y la "Tarifa del
                            Impuesto al Valor Agregado para componente
                            de surtido" Validación: Se verificará el
                            cumplimiento de la nota 8
                        :ivar codigo_impuesto_otrosurtido: Será
                            obligatorio en caso de utilizar el código 99
                            de "Otros" de la nota 8. Se debe describir
                            puntualmente el impuesto utilizado.
                            Validación: Deberá contener mínimo 5
                            caracteres y un máximo de 100
                        :ivar codigo_tarifa_ivasurtido: Se convierte en
                            obligatorio cuando se usa el código 01 de
                            impuestos de surtido Validación: Se
                            verificará el cumplimiento de nota 8.1.
                            cuando se utilice el código 01 de campo
                            código del impuesto.
                        :ivar tarifa_surtido: Este campo es de condición
                            obligatoria, cuando el componente este
                            gravado con alguna tarifa de impuesto, según
                            corresponda. Debe de expresarse el
                            porcentaje como número entero (Ejemplo: la
                            tarifa del 13% se debe de reflejar como 13,
                            la tarifa del 1% como 1, o bien la tarifa
                            del 0.5% como 0.5)
                        :ivar datos_impuesto_especifico_surtido: Datos
                            para Impuestos Específicos para componente
                            de surtido
                        :ivar monto_impuesto_surtido: Este campo será de
                            condición obligatoria, cuando el componente
                            este gravado con algún impuesto. Es un
                            número decimal compuesto por 13 enteros y 5
                            decimales
                        """

                        codigo_impuesto_surtido: Optional[
                            CodigoImpuestoType
                        ] = field(
                            default=None,
                            metadata={
                                "name": "CodigoImpuestoSurtido",
                                "type": "Element",
                                "required": True,
                            },
                        )
                        codigo_impuesto_otrosurtido: Optional[str] = field(
                            default=None,
                            metadata={
                                "name": "CodigoImpuestoOTROSurtido",
                                "type": "Element",
                                "min_length": 5,
                                "max_length": 100,
                            },
                        )
                        codigo_tarifa_ivasurtido: Optional[
                            CodigoTarifaIvatype
                        ] = field(
                            default=None,
                            metadata={
                                "name": "CodigoTarifaIVASurtido",
                                "type": "Element",
                            },
                        )
                        tarifa_surtido: Optional[Decimal] = field(
                            default=None,
                            metadata={
                                "name": "TarifaSurtido",
                                "type": "Element",
                                "total_digits": 4,
                                "fraction_digits": 2,
                            },
                        )
                        datos_impuesto_especifico_surtido: Optional[
                            "FacturaElectronica.DetalleServicio.LineaDetalle.DetalleSurtido.LineaDetalleSurtido.ImpuestoSurtido.DatosImpuestoEspecificoSurtido"
                        ] = field(
                            default=None,
                            metadata={
                                "name": "DatosImpuestoEspecificoSurtido",
                                "type": "Element",
                            },
                        )
                        monto_impuesto_surtido: Optional[Decimal] = field(
                            default=None,
                            metadata={
                                "name": "MontoImpuestoSurtido",
                                "type": "Element",
                                "required": True,
                                "min_inclusive": Decimal("0"),
                                "max_inclusive": Decimal(
                                    "9999999999999.99999"
                                ),
                                "total_digits": 18,
                                "fraction_digits": 5,
                            },
                        )

                        @dataclass
                        class DatosImpuestoEspecificoSurtido:
                            """
                            :ivar cantidad_unidad_medida_surtido:
                                Cantidad de la unidad de medida a
                                utilizar para componente de surtido.
                                Este campo es de condición obligatoria,
                                cuando se utilicen los códigos de
                                impuesto 04, 05 y 06 de la nota 8
                            :ivar porcentaje_surtido: Porcentaje en
                                componente de surtido.  Este campo es de
                                condición obligatoria, cuando se utilice
                                el código de impuesto 04 de la nota 8.
                                Debe de expresarse el porcentaje como
                                número entero (Ejemplo: la tarifa del
                                13% se debe de reflejar como 13, la
                                tarifa del 1% como 1, o bien la tarifa
                                del 0.5% como 0.5)
                            :ivar proporcion_surtido: Este campo es de
                                condición obligatoria, cuando se utilice
                                el código de impuesto 04 de la nota 8
                                Este campo se obtiene de multiplicar la
                                "Cantidad de la unidad de medida a
                                utilizar" por el "Porcentaje"
                            :ivar volumen_unidad_consumo_surtido:
                                Volumen por Unidad de Consumo componente
                                de surtido.  Este campo es de condición
                                obligatoria, cuando se utilice el código
                                de impuesto 05 de la nota 8
                            :ivar impuesto_unidad_surtido: Este campo es
                                de condición obligatoria, cuando se
                                utilicen los códigos de impuesto 04, 05
                                y 06 de la nota 8
                            """

                            cantidad_unidad_medida_surtido: Optional[
                                Decimal
                            ] = field(
                                default=None,
                                metadata={
                                    "name": "CantidadUnidadMedidaSurtido",
                                    "type": "Element",
                                    "required": True,
                                    "total_digits": 7,
                                    "fraction_digits": 2,
                                },
                            )
                            porcentaje_surtido: Optional[Decimal] = field(
                                default=None,
                                metadata={
                                    "name": "PorcentajeSurtido",
                                    "type": "Element",
                                    "total_digits": 4,
                                    "fraction_digits": 2,
                                },
                            )
                            proporcion_surtido: Optional[Decimal] = field(
                                default=None,
                                metadata={
                                    "name": "ProporcionSurtido",
                                    "type": "Element",
                                    "total_digits": 10,
                                    "fraction_digits": 5,
                                },
                            )
                            volumen_unidad_consumo_surtido: Optional[
                                Decimal
                            ] = field(
                                default=None,
                                metadata={
                                    "name": "VolumenUnidadConsumoSurtido",
                                    "type": "Element",
                                    "total_digits": 7,
                                    "fraction_digits": 2,
                                },
                            )
                            impuesto_unidad_surtido: Optional[Decimal] = field(
                                default=None,
                                metadata={
                                    "name": "ImpuestoUnidadSurtido",
                                    "type": "Element",
                                    "required": True,
                                    "min_inclusive": Decimal("0"),
                                    "max_inclusive": Decimal(
                                        "9999999999999.99999"
                                    ),
                                    "total_digits": 18,
                                    "fraction_digits": 5,
                                },
                            )

    @dataclass
    class ResumenFactura:
        """
        :ivar codigo_tipo_moneda:
        :ivar total_serv_gravados: Total de los servicios gravados con
            IVA
        :ivar total_serv_exentos: Total de los servicios exentos de IVA
        :ivar total_serv_exonerado: Total servicios exonerados del IVA
        :ivar total_serv_no_sujeto: Este campo será de condición
            obligatoria, cuando se seleccionen códigos CAByS que
            correspondan a un servicio y el servicio sea No Sujeto de
            IVA
        :ivar total_mercancias_gravadas: Total mercancias gravadas con
            IVA
        :ivar total_mercancias_exentas: Total mercancias exentas de IVA
        :ivar total_merc_exonerada: Total mercancías exoneradas del IVA
        :ivar total_merc_no_sujeta: Este campo será de condición
            obligatoria, cuando se seleccionen códigos CAByS que
            correspondan a una mercancía y la mercancía sea No Sujeta de
            IVA
        :ivar total_gravado: Total gravado. se obtiene de la suma del
            total servicios gravados con IV + total mercancias gravadas
            con IV
        :ivar total_exento: Total Exento, se obtiene de la suma de los
            campos total servicios exentos IV mas total mercancias
            exentas IV
        :ivar total_exonerado: Se obtiene de la suma de los campos
            "total servicios exonerados de IVA" mas "total de mercancías
            exoneradas del IVA".
        :ivar total_no_sujeto: Se obtiene de la suma de los campos
            "Total servicios No Sujetos de IVA" mas "Total mercancías No
            Sujetas de IVA".
        :ivar total_venta: Se obtiene de la sumatoria de los campos
            “total gravado”, “total exento”, “Total Exonerado” y “Total
            No Sujeto
        :ivar total_descuentos: Se obtiene de la suma de todos los campo
            de monto de descuento concedido
        :ivar total_venta_neta: Se obtiene de la resta de los campos
            total venta menos total descuento
        :ivar total_desglose_impuesto: Tipo complejo que contiene los
            montos desglosados por impuesto cobrado en el comprobante
            electrónico.
        :ivar total_impuesto: Se obtiene de la suma de todos campos
            monto del impuesto
        :ivar total_imp_asum_emisor_fabrica: Este campo es de condición
            obligatoria, cuando existen producto/servicio gravados con
            algún impuesto en las líneas de detalle que sean asumidos
            por el emisor
        :ivar total_ivadevuelto: IVA Devuelto
        :ivar total_otros_cargos: Total Otros Cargos
        :ivar medio_pago:
        :ivar total_comprobante: Se obtiene de la suma de los campos
            "total venta neta", "monto total del impuesto" y "total
            otros cargos" menos "total IVA devuelto", en caso de contar
            con dichos campos.
        """

        codigo_tipo_moneda: Optional[CodigoMonedaType] = field(
            default=None,
            metadata={
                "name": "CodigoTipoMoneda",
                "type": "Element",
                "required": True,
            },
        )
        total_serv_gravados: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalServGravados",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_serv_exentos: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalServExentos",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_serv_exonerado: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalServExonerado",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_serv_no_sujeto: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalServNoSujeto",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_mercancias_gravadas: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalMercanciasGravadas",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_mercancias_exentas: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalMercanciasExentas",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_merc_exonerada: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalMercExonerada",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_merc_no_sujeta: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalMercNoSujeta",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_gravado: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalGravado",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_exento: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalExento",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_exonerado: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalExonerado",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_no_sujeto: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalNoSujeto",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_venta: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalVenta",
                "type": "Element",
                "required": True,
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_descuentos: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalDescuentos",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_venta_neta: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalVentaNeta",
                "type": "Element",
                "required": True,
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_desglose_impuesto: List[
            "FacturaElectronica.ResumenFactura.TotalDesgloseImpuesto"
        ] = field(
            default_factory=list,
            metadata={
                "name": "TotalDesgloseImpuesto",
                "type": "Element",
                "max_occurs": 1000,
            },
        )
        total_impuesto: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalImpuesto",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_imp_asum_emisor_fabrica: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalImpAsumEmisorFabrica",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_ivadevuelto: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalIVADevuelto",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        total_otros_cargos: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalOtrosCargos",
                "type": "Element",
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )
        medio_pago: List["FacturaElectronica.ResumenFactura.MedioPago"] = (
            field(
                default_factory=list,
                metadata={
                    "name": "MedioPago",
                    "type": "Element",
                    "max_occurs": 4,
                },
            )
        )
        total_comprobante: Optional[Decimal] = field(
            default=None,
            metadata={
                "name": "TotalComprobante",
                "type": "Element",
                "required": True,
                "min_inclusive": Decimal("0"),
                "max_inclusive": Decimal("9999999999999.99999"),
                "total_digits": 18,
                "fraction_digits": 5,
            },
        )

        @dataclass
        class TotalDesgloseImpuesto:
            """
            :ivar codigo: Indicará los códigos de impuesto registrados
                en las líneas de detalle.
            :ivar codigo_tarifa_iva:
            :ivar total_monto_impuesto: Se obtiene de la sumatoria del
                monto por código de impuesto cobrado en el comprobante
                electrónico
            """

            codigo: Optional[CodigoImpuestoType] = field(
                default=None,
                metadata={
                    "name": "Codigo",
                    "type": "Element",
                    "required": True,
                },
            )
            codigo_tarifa_iva: Optional[CodigoTarifaIvatype] = field(
                default=None,
                metadata={
                    "name": "CodigoTarifaIVA",
                    "type": "Element",
                },
            )
            total_monto_impuesto: Optional[Decimal] = field(
                default=None,
                metadata={
                    "name": "TotalMontoImpuesto",
                    "type": "Element",
                    "required": True,
                    "min_inclusive": Decimal("0"),
                    "max_inclusive": Decimal("9999999999999.99999"),
                    "total_digits": 18,
                    "fraction_digits": 5,
                },
            )

        @dataclass
        class MedioPago:
            """
            :ivar tipo_medio_pago: Corresponde al medio de pago
                empleado: 01 - Efectivo, 02 - Tarjeta, 03 - Cheque, 04 -
                Transferencia - depósito bancario, 05 - Recaudado por
                terceros, 06 - SINPE  MOVIL, 07 - Plataforma Digital, 99
                -  Otros
            :ivar medio_pago_otros: Será obligatorio en caso de utilizar
                el código 99 de "Otros" de la nota 6. Se debe describir
                puntualmente el medio de pago utilizado
            :ivar total_medio_pago: Se deberá detallar el monto
                correspondiente al tipo de pago seleccionado. Se volverá
                obligatorio cuando se utilice más de un medio de pago.
            """

            tipo_medio_pago: Optional[MedioPagoTipoMedioPago] = field(
                default=None,
                metadata={
                    "name": "TipoMedioPago",
                    "type": "Element",
                },
            )
            medio_pago_otros: Optional[str] = field(
                default=None,
                metadata={
                    "name": "MedioPagoOtros",
                    "type": "Element",
                    "min_length": 3,
                    "max_length": 100,
                },
            )
            total_medio_pago: Optional[Decimal] = field(
                default=None,
                metadata={
                    "name": "TotalMedioPago",
                    "type": "Element",
                    "min_inclusive": Decimal("0"),
                    "max_inclusive": Decimal("9999999999999.99999"),
                    "total_digits": 18,
                    "fraction_digits": 5,
                },
            )

    @dataclass
    class InformacionReferencia:
        """
        :ivar tipo_doc_ir: Tipo de documento de referencia
        :ivar tipo_doc_ref_otro: Será obligatorio en caso de utilizar el
            código 99 de “Otros” de la nota 10. Se debe describir
            puntualmente el tipo de documento utilizado
        :ivar numero: Clave numérica del comprobante electrónico o
            consecutivo del documento de referencia
        :ivar fecha_emision_ir: Fecha de emisión del documento de
            referencia
        :ivar codigo: Código de referencia. 01 Anula documento de
            referencia, 02 Corrige texto de documento de referencia, 04
            Referencia a otro documento, 05 Sustituye comprobante
            provisional por contigencia, 99 Otros
        :ivar codigo_referencia_otro: Será obligatorio en caso de
            utilizar el código 99 de “Otros” de la nota 9. Se debe
            describir puntualmente el código de referencia utilizado
        :ivar razon: Razón de referencia
        """

        tipo_doc_ir: Optional[TipoDocReferenciaType] = field(
            default=None,
            metadata={
                "name": "TipoDocIR",
                "type": "Element",
                "required": True,
            },
        )
        tipo_doc_ref_otro: Optional[str] = field(
            default=None,
            metadata={
                "name": "TipoDocRefOTRO",
                "type": "Element",
                "min_length": 5,
                "max_length": 100,
            },
        )
        numero: Optional[str] = field(
            default=None,
            metadata={
                "name": "Numero",
                "type": "Element",
                "max_length": 50,
            },
        )
        fecha_emision_ir: Optional[XmlDateTime] = field(
            default=None,
            metadata={
                "name": "FechaEmisionIR",
                "type": "Element",
                "required": True,
            },
        )
        codigo: Optional[CodigoReferenciaType] = field(
            default=None,
            metadata={
                "name": "Codigo",
                "type": "Element",
            },
        )
        codigo_referencia_otro: Optional[str] = field(
            default=None,
            metadata={
                "name": "CodigoReferenciaOTRO",
                "type": "Element",
                "min_length": 5,
                "max_length": 100,
            },
        )
        razon: Optional[str] = field(
            default=None,
            metadata={
                "name": "Razon",
                "type": "Element",
                "max_length": 180,
            },
        )

    @dataclass
    class Otros:
        """
        :ivar otro_texto: Elemento opcional que se puede utilizar para
            almacenar texto.
        :ivar otro_contenido: Elemento opcional que se puede utilizar
            para almacenar texto.
        """

        otro_texto: List["FacturaElectronica.Otros.OtroTexto"] = field(
            default_factory=list,
            metadata={
                "name": "OtroTexto",
                "type": "Element",
            },
        )
        otro_contenido: List["FacturaElectronica.Otros.OtroContenido"] = field(
            default_factory=list,
            metadata={
                "name": "OtroContenido",
                "type": "Element",
            },
        )

        @dataclass
        class OtroTexto:
            """
            :ivar value:
            :ivar codigo: Código opcional para facilitar la
                identificación del elemento.
            """

            value: str = field(
                default="",
                metadata={
                    "required": True,
                    "max_length": 500,
                },
            )
            codigo: Optional[str] = field(
                default=None,
                metadata={
                    "type": "Attribute",
                },
            )

        @dataclass
        class OtroContenido:
            """
            :ivar value:
            :ivar codigo: Código opcional para facilitar la
                identificación del elemento.
            """

            value: str = field(
                default="",
                metadata={
                    "required": True,
                    "max_length": 500,
                },
            )
            codigo: Optional[str] = field(
                default=None,
                metadata={
                    "type": "Attribute",
                },
            )
