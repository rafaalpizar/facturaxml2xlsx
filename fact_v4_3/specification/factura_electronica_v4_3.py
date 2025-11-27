from dataclasses import dataclass, field
from decimal import Decimal
from enum import Enum
from typing import List, Optional

from xsdata.models.datatype import XmlDateTime

__NAMESPACE__ = "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica"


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
    XAG = "XAG"
    XAU = "XAU"
    XBA = "XBA"
    XBB = "XBB"
    XBC = "XBC"
    XBD = "XBD"
    XCD = "XCD"
    XDR = "XDR"
    XOF = "XOF"
    XPD = "XPD"
    XPF = "XPF"
    XPT = "XPT"
    XSU = "XSU"
    XTS = "XTS"
    XUA = "XUA"
    XXX = "XXX"
    YER = "YER"
    ZAR = "ZAR"
    ZMW = "ZMW"
    ZWL = "ZWL"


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


@dataclass
class DescuentoType:
    """
    :ivar monto_descuento: Monto de descuento concedido, el cual es
        obligatorio si existe descuento
    :ivar naturaleza_descuento: Naturaleza del descuento, que es
        obligatorio si existe descuento
    """

    monto_descuento: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "MontoDescuento",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("9999999999999.99999"),
            "total_digits": 18,
            "fraction_digits": 5,
        },
    )
    naturaleza_descuento: Optional[str] = field(
        default=None,
        metadata={
            "name": "NaturalezaDescuento",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
            "max_length": 80,
        },
    )


class ExoneracionTypeTipoDocumento(Enum):
    """
    :cvar VALUE_01: Compras Autorizadas
    :cvar VALUE_02: Ventas exentas a diplomáticos
    :cvar VALUE_03: Autorizado por Ley Especial
    :cvar VALUE_04: Exenciones Direccion General de Hacienda
    :cvar VALUE_05: Transitorio V
    :cvar VALUE_06: Transitorio IX
    :cvar VALUE_07: Transitorio XVII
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
    :cvar VALUE_09: Pago del servicios prestado al Estado
    :cvar VALUE_10: Venta a crédito en IVA hasta 90 días (Artículo 27,
        LIVA)
    :cvar VALUE_11: Pago de venta a crédito en IVA hasta 90 días
        (Artículo 27, LIVA)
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


class FacturaElectronicaMedioPago(Enum):
    """
    :cvar VALUE_01: Efectivo
    :cvar VALUE_02: Tarjeta
    :cvar VALUE_03: Cheque
    :cvar VALUE_04: Transferencia - depósito bancario
    :cvar VALUE_05: Recaudado por terceros
    :cvar VALUE_99: Otros
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_99 = "99"


class IdentificacionTypeTipo(Enum):
    """
    :cvar VALUE_01: Cedula Fisica
    :cvar VALUE_02: Cedula Juridica
    :cvar VALUE_03: DIMEX
    :cvar VALUE_04: NITE
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"


class ImpuestoTypeCodigo(Enum):
    """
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


class ImpuestoTypeCodigoTarifa(Enum):
    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_03 = "03"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_06 = "06"
    VALUE_07 = "07"
    VALUE_08 = "08"
    VALUE_09 = "09"


class InformacionReferenciaCodigo(Enum):
    """
    :cvar VALUE_01: Anula documento de referencia
    :cvar VALUE_02: Corrige monto
    :cvar VALUE_04: Referencia a otro documento
    :cvar VALUE_05: Sustituye comprobante provisional por contigencia
    :cvar VALUE_99: Otros
    """

    VALUE_01 = "01"
    VALUE_02 = "02"
    VALUE_04 = "04"
    VALUE_05 = "05"
    VALUE_99 = "99"


class InformacionReferenciaTipoDoc(Enum):
    """
    :cvar VALUE_01: Factura electrónica
    :cvar VALUE_02: Nota de debido electrónica
    :cvar VALUE_03: nota de crédito electrónica
    :cvar VALUE_04: Tiquete electrónico
    :cvar VALUE_05: Nota de despacho
    :cvar VALUE_06: Contrato
    :cvar VALUE_07: Procedimiento
    :cvar VALUE_08: Comprobante emitido en contigencia
    :cvar VALUE_09:
    :cvar VALUE_10:
    :cvar VALUE_11:
    :cvar VALUE_12:
    :cvar VALUE_13:
    :cvar VALUE_99: Otros
    :cvar VALUE_14:
    :cvar VALUE_15:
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


class OtrosCargosTypeTipoDocumento(Enum):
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
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
            "total_digits": 3,
        },
    )
    num_telefono: Optional[int] = field(
        default=None,
        metadata={
            "name": "NumTelefono",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
            "total_digits": 20,
        },
    )


@dataclass
class UbicacionType:
    provincia: Optional[str] = field(
        default=None,
        metadata={
            "name": "Provincia",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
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
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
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
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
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
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "total_digits": 2,
            "pattern": r"\d\d",
        },
    )
    otras_senas: Optional[str] = field(
        default=None,
        metadata={
            "name": "OtrasSenas",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
            "max_length": 250,
        },
    )


class UnidadMedidaType(Enum):
    """
    Unidades de Medida basadas en el estándar RTC 443:2010.

    :cvar AL: Alquiler de uso habitacional
    :cvar ALC: Alquiler de uso comercial
    :cvar CM: Comisiones
    :cvar I: Intereses
    :cvar OS: Otro tipo de servicios
    :cvar SP: Servicios Profesionales
    :cvar SPE: Servicios Personales
    :cvar ST: Servicios Técnicos
    :cvar D: Día
    :cvar M: Metro
    :cvar KG: Kilogramo
    :cvar S: Segundo
    :cvar A: Ampere
    :cvar K: Kelvin
    :cvar MOL: Mol
    :cvar CD: Candela
    :cvar M_1: metro cuadrado
    :cvar M_2: metro cúbico
    :cvar M_S: metro por segundo
    :cvar M_S_1: metro por segundo cuadrado
    :cvar VALUE_1_M: 1 por metro
    :cvar KG_M: kilogramo por metro cúbico
    :cvar A_M: ampere por metro cuadrado
    :cvar A_M_1: ampere por metro
    :cvar MOL_M: mol por metro cúbico
    :cvar CD_M: candela por metro cuadrado
    :cvar VALUE_1: uno (indice de refracción)
    :cvar RAD: radián
    :cvar SR: estereorradián
    :cvar HZ: hertz
    :cvar N: newton
    :cvar PA: pascal
    :cvar J: Joule
    :cvar W: Watt
    :cvar C: coulomb
    :cvar V: volt
    :cvar F: farad
    :cvar OHM_SIGN: ohm
    :cvar S_1: siemens
    :cvar WB: weber
    :cvar T: tesla
    :cvar H: henry
    :cvar C_1: grado Celsius
    :cvar LM: lumen
    :cvar LX: lux
    :cvar BQ: Becquerel
    :cvar GY: gray
    :cvar SV: sievert
    :cvar KAT: katal
    :cvar PA_S: pascal segundo
    :cvar N_M: newton metro
    :cvar N_M_1: newton por metro
    :cvar RAD_S: radián por segundo
    :cvar RAD_S_1: radián por segundo cuadrado
    :cvar W_M: watt por metro cuadrado
    :cvar J_K: joule por kelvin
    :cvar J_KG_K: joule por kilogramo kelvin
    :cvar J_KG: joule por kilogramo
    :cvar W_M_K: watt por metro kevin
    :cvar J_M: joule por metro cúbico
    :cvar V_M: volt por metro
    :cvar C_M_1: coulomb por metro cúbico
    :cvar C_M_2: coulomb por metro cuadrado
    :cvar F_M: farad por metro
    :cvar H_M: henry por metro
    :cvar J_MOL: joule por mol
    :cvar J_MOL_K: joule por mol kelvin
    :cvar C_KG: coulomb por kilogramo
    :cvar GY_S: gray por segundo
    :cvar W_SR: watt por estereorradián
    :cvar W_M_SR: watt por metro cuadrado estereorradián
    :cvar KAT_M: katal por metro cúbico
    :cvar MIN: minuto
    :cvar H_1: hora
    :cvar MASCULINE_ORDINAL_INDICATOR: grado
    :cvar ACUTE_ACCENT: minuto
    :cvar ACUTE_ACCENT_ACUTE_ACCENT: segundo
    :cvar L: litro
    :cvar T_1: tonelada
    :cvar NP: neper
    :cvar B: bel
    :cvar E_V: electronvolt
    :cvar U: unidad de masa atómica unificada
    :cvar UA: unidad astronómica
    :cvar UNID: unidad
    :cvar GAL: galón
    :cvar G: gramo
    :cvar KM: kilometro
    :cvar KW: kilovatios
    :cvar LN: pulgada
    :cvar CM_3: centimetro
    :cvar M_L: mililitro
    :cvar MM: milimetro
    :cvar OZ: onzas
    :cvar OTROS:
    """

    AL = "Al"
    ALC = "Alc"
    CM = "Cm"
    I = "I"
    OS = "Os"
    SP = "Sp"
    SPE = "Spe"
    ST = "St"
    D = "d"
    M = "m"
    KG = "kg"
    S = "s"
    A = "A"
    K = "K"
    MOL = "mol"
    CD = "cd"
    M_1 = "m²"
    M_2 = "m³"
    M_S = "m/s"
    M_S_1 = "m/s²"
    VALUE_1_M = "1/m"
    KG_M = "kg/m³"
    A_M = "A/m²"
    A_M_1 = "A/m"
    MOL_M = "mol/m³"
    CD_M = "cd/m²"
    VALUE_1 = "1"
    RAD = "rad"
    SR = "sr"
    HZ = "Hz"
    N = "N"
    PA = "Pa"
    J = "J"
    W = "W"
    C = "C"
    V = "V"
    F = "F"
    OHM_SIGN = "Ω"
    S_1 = "S"
    WB = "Wb"
    T = "T"
    H = "H"
    C_1 = "°C"
    LM = "lm"
    LX = "lx"
    BQ = "Bq"
    GY = "Gy"
    SV = "Sv"
    KAT = "kat"
    PA_S = "Pa·s"
    N_M = "N·m"
    N_M_1 = "N/m"
    RAD_S = "rad/s"
    RAD_S_1 = "rad/s²"
    W_M = "W/m²"
    J_K = "J/K"
    J_KG_K = "J/(kg·K)"
    J_KG = "J/kg"
    W_M_K = "W/(m·K)"
    J_M = "J/m³"
    V_M = "V/m"
    C_M_1 = "C/m³"
    C_M_2 = "C/m²"
    F_M = "F/m"
    H_M = "H/m"
    J_MOL = "J/mol"
    J_MOL_K = "J/(mol·K)"
    C_KG = "C/kg"
    GY_S = "Gy/s"
    W_SR = "W/sr"
    W_M_SR = "W/(m²·sr)"
    KAT_M = "kat/m³"
    MIN = "min"
    H_1 = "h"
    MASCULINE_ORDINAL_INDICATOR = "º"
    ACUTE_ACCENT = "´"
    ACUTE_ACCENT_ACUTE_ACCENT = "´´"
    L = "L"
    T_1 = "t"
    NP = "Np"
    B = "B"
    E_V = "eV"
    U = "u"
    UA = "ua"
    UNID = "Unid"
    GAL = "Gal"
    G = "g"
    KM = "Km"
    KW = "Kw"
    LN = "ln"
    CM_3 = "cm"
    M_L = "mL"
    MM = "mm"
    OZ = "Oz"
    OTROS = "Otros"


@dataclass
class CodigoMonedaType:
    """
    :ivar codigo_moneda: Código de la moneda de acuerdo al ISO 4217
    :ivar tipo_cambio: Tipo de cambio
    """

    codigo_moneda: Optional[CodigoMonedaTypeCodigoMoneda] = field(
        default=None,
        metadata={
            "name": "CodigoMoneda",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
        },
    )
    tipo_cambio: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "TipoCambio",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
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
    :ivar tipo: Tipo de código de producto o servicio: 01: Código del
        producto del vendedor, 02 Código del producto del comprador, 03
        Código del producto asignado por la industria, 04 Código de uso
        interno, 99 Otros
    :ivar codigo: Código del producto o servicio
    """

    tipo: Optional[CodigoTypeTipo] = field(
        default=None,
        metadata={
            "name": "Tipo",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
        },
    )
    codigo: Optional[str] = field(
        default=None,
        metadata={
            "name": "Codigo",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "max_length": 20,
        },
    )


@dataclass
class ExoneracionType:
    """
    :ivar tipo_documento: Tipo de documento de exoneración o
        autorización. 01 Compras Autorizadas, 02 Ventas exentas a
        diplomáticos, 03 Autorizado por Ley Especial, 04 Exenciones
        Dirección General de Hacienda, 05 Transitorio V, 06 Transitorio
        IX, 07 Transitorio XVII, 99 Otros
    :ivar numero_documento: Número de documento de exoneración o
        autorización
    :ivar nombre_institucion: Nombre de la institución o dependencia que
        emitió la exoneración
    :ivar fecha_emision: Fecha y hora de la emisión del documento de
        exoneración o autorización.
    :ivar porcentaje_exoneracion: Tarifa exonerada
    :ivar monto_exoneracion: Monto del impuesto exonerado
    """

    tipo_documento: Optional[ExoneracionTypeTipoDocumento] = field(
        default=None,
        metadata={
            "name": "TipoDocumento",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
        },
    )
    numero_documento: Optional[str] = field(
        default=None,
        metadata={
            "name": "NumeroDocumento",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
            "max_length": 40,
        },
    )
    nombre_institucion: Optional[str] = field(
        default=None,
        metadata={
            "name": "NombreInstitucion",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
            "max_length": 160,
        },
    )
    fecha_emision: Optional[XmlDateTime] = field(
        default=None,
        metadata={
            "name": "FechaEmision",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
        },
    )
    porcentaje_exoneracion: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "PorcentajeExoneracion",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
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
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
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
        Jurídica, 03 DIMEX, 04 NITE
    :ivar numero: Número de identificación, el contribuyente debe estar
        inscrito ante la Administración Tributaria
    """

    tipo: Optional[IdentificacionTypeTipo] = field(
        default=None,
        metadata={
            "name": "Tipo",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
        },
    )
    numero: Optional[str] = field(
        default=None,
        metadata={
            "name": "Numero",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
            "max_length": 12,
            "pattern": r"\d{9,12}",
        },
    )


@dataclass
class OtrosCargosType:
    """
    :ivar tipo_documento: 01 Contribución parafiscal, 02 Timbre de la
        Cruz Roja, 03 Timbre de Benemérito Cuerpo de Bomberos de Costa
        Rica, 04 Cobro de un tercero, 05 Costos de Exportación, 06
        Impuesto de Servicio 10%, 07 Timbre de Colegios Profesionales,
        99 Otros Cargos
    :ivar numero_identidad_tercero: Número de cédula física/
        jurídica/NITE/DIMEX del emisor
    :ivar nombre_tercero: Nombre o razón social del receptor
    :ivar detalle: Detalle de otros cargos
    :ivar porcentaje:
    :ivar monto_cargo: Monto del cargo
    """

    tipo_documento: Optional[OtrosCargosTypeTipoDocumento] = field(
        default=None,
        metadata={
            "name": "TipoDocumento",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
        },
    )
    numero_identidad_tercero: Optional[str] = field(
        default=None,
        metadata={
            "name": "NumeroIdentidadTercero",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "max_length": 12,
        },
    )
    nombre_tercero: Optional[str] = field(
        default=None,
        metadata={
            "name": "NombreTercero",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "max_length": 100,
        },
    )
    detalle: Optional[str] = field(
        default=None,
        metadata={
            "name": "Detalle",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
            "max_length": 160,
        },
    )
    porcentaje: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "Porcentaje",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "min_inclusive": Decimal("0"),
            "total_digits": 6,
            "fraction_digits": 5,
        },
    )
    monto_cargo: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "MontoCargo",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
            "min_inclusive": Decimal("0"),
            "max_inclusive": Decimal("9999999999999.99999"),
            "total_digits": 18,
            "fraction_digits": 5,
        },
    )


@dataclass
class EmisorType:
    """
    :ivar nombre: Nombre o razon social
    :ivar identificacion:
    :ivar nombre_comercial: En caso de que se cuente con nombre
        comercial debe indicarse
    :ivar ubicacion:
    :ivar telefono:
    :ivar fax:
    :ivar correo_electronico: Debe cumplir con la siguiente estructura:
        \\s*\\w+([-+.']\\w+)*@\\w+([-.]\\w+)*\\.\\w+([-.]\\w+)*\\s*
    """

    nombre: Optional[str] = field(
        default=None,
        metadata={
            "name": "Nombre",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
            "max_length": 100,
        },
    )
    identificacion: Optional[IdentificacionType] = field(
        default=None,
        metadata={
            "name": "Identificacion",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
        },
    )
    nombre_comercial: Optional[str] = field(
        default=None,
        metadata={
            "name": "NombreComercial",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "max_length": 80,
        },
    )
    ubicacion: Optional[UbicacionType] = field(
        default=None,
        metadata={
            "name": "Ubicacion",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
        },
    )
    telefono: Optional[TelefonoType] = field(
        default=None,
        metadata={
            "name": "Telefono",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "nillable": True,
        },
    )
    fax: Optional[TelefonoType] = field(
        default=None,
        metadata={
            "name": "Fax",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "nillable": True,
        },
    )
    correo_electronico: Optional[str] = field(
        default=None,
        metadata={
            "name": "CorreoElectronico",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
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
    :ivar codigo_tarifa: Código de la tarifa del impuesto. 01 Tarifa 0%
        (Exento), 02 Tarifa Reducida 1%, 03 Tarifa reducida 2%, 04
        Tarifa reducida 4%, 05 Transitorio 0%, 06 Transitorio 4%, 07
        Transitorio 8%, 08 Tarifa General 13%, 09 Tarifa reducida 0.5%
    :ivar tarifa: Tarifa del impuesto
    :ivar factor_iva: Factor del impuesto
    :ivar monto: Monto del impuesto
    :ivar exoneracion:
    """

    codigo: Optional[ImpuestoTypeCodigo] = field(
        default=None,
        metadata={
            "name": "Codigo",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
        },
    )
    codigo_tarifa: Optional[ImpuestoTypeCodigoTarifa] = field(
        default=None,
        metadata={
            "name": "CodigoTarifa",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
        },
    )
    tarifa: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "Tarifa",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "total_digits": 4,
            "fraction_digits": 2,
        },
    )
    factor_iva: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "FactorIVA",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "total_digits": 5,
            "fraction_digits": 4,
        },
    )
    monto: Optional[Decimal] = field(
        default=None,
        metadata={
            "name": "Monto",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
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
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
        },
    )


@dataclass
class ReceptorType:
    """
    :ivar nombre: Nombre o razon social
    :ivar identificacion:
    :ivar identificacion_extranjero: Este campo será de condición
        obligatoria, cuando el cliente lo requiera
    :ivar nombre_comercial: En caso de que se cuente con nombre
        comercial debe indicarse
    :ivar ubicacion:
    :ivar otras_senas_extranjero: Campo para incluir la direccion del
        extranjero, en caso de requerirse.
    :ivar telefono:
    :ivar fax:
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
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
            "max_length": 100,
        },
    )
    identificacion: Optional[IdentificacionType] = field(
        default=None,
        metadata={
            "name": "Identificacion",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "required": True,
        },
    )
    identificacion_extranjero: Optional[str] = field(
        default=None,
        metadata={
            "name": "IdentificacionExtranjero",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "max_length": 20,
        },
    )
    nombre_comercial: Optional[str] = field(
        default=None,
        metadata={
            "name": "NombreComercial",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "max_length": 80,
        },
    )
    ubicacion: Optional[UbicacionType] = field(
        default=None,
        metadata={
            "name": "Ubicacion",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
        },
    )
    otras_senas_extranjero: Optional[str] = field(
        default=None,
        metadata={
            "name": "OtrasSenasExtranjero",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "max_length": 300,
        },
    )
    telefono: Optional[TelefonoType] = field(
        default=None,
        metadata={
            "name": "Telefono",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
        },
    )
    fax: Optional[TelefonoType] = field(
        default=None,
        metadata={
            "name": "Fax",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
        },
    )
    correo_electronico: Optional[str] = field(
        default=None,
        metadata={
            "name": "CorreoElectronico",
            "type": "Element",
            "namespace": "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica",
            "max_length": 160,
        },
    )


@dataclass
class FacturaElectronica:
    """
    Elemento Raiz de la Facturacion Electrónica.

    :ivar clave: Corresponde a la clave del comprobante. Es un campo de
        50 posiciones y se tiene que utilizar para la consulta del
        código QR. Ver nota 1 y 4.1
    :ivar codigo_actividad: Se debe indicar el código de la actividad
        económica a la cual corresponde el comprobante electrónico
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
    :ivar plazo_credito: Plazo del crédito, es obligatorio cuando la
        venta del producto o prestación del servicio sea a crédito
    :ivar medio_pago: Corresponde al medio de pago empleado: 01
        Efectivo, 02 Tarjeta, 03 Cheque, 04 Transferencia - depósito
        bancario, 05 - Recaudado por terceros, 99 Otros
    :ivar detalle_servicio: Detalle de la mercancia o servicio prestado.
    :ivar otros_cargos: Información sobre otros cargos
    :ivar resumen_factura:
    :ivar informacion_referencia:
    :ivar otros:
    :ivar signature:
    """

    class Meta:
        namespace = "https://cdn.comprobanteselectronicos.go.cr/xml-schemas/v4.3/facturaElectronica"

    clave: Optional[str] = field(
        default=None,
        metadata={
            "name": "Clave",
            "type": "Element",
            "required": True,
            "pattern": r"\d{50,50}",
        },
    )
    codigo_actividad: Optional[str] = field(
        default=None,
        metadata={
            "name": "CodigoActividad",
            "type": "Element",
            "required": True,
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
    plazo_credito: Optional[str] = field(
        default=None,
        metadata={
            "name": "PlazoCredito",
            "type": "Element",
            "max_length": 10,
        },
    )
    medio_pago: List[FacturaElectronicaMedioPago] = field(
        default_factory=list,
        metadata={
            "name": "MedioPago",
            "type": "Element",
            "min_occurs": 1,
            "max_occurs": 4,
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
    signature: Optional[str] = field(
        default=None,
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "http://www.w3.org/2000/09/xmldsig#",
            "required": True,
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
            :ivar codigo: Código de Producto/servicio
            :ivar codigo_comercial:
            :ivar cantidad: Cantidad
            :ivar unidad_medida: Unidad de medida
            :ivar unidad_medida_comercial: Unidad de medida comercial
            :ivar detalle: Detalle de la mercancia transferida o
                servicio prestado
            :ivar precio_unitario: Precio Unitario
            :ivar monto_total: Se obtiene de multiplicar el campo
                cantidad por el campo precio unitario
            :ivar descuento:
            :ivar sub_total: Se obtiene de la resta del campo monto
                total menos monto de descuento concedido
            :ivar base_imponible: Base imponible especial
            :ivar impuesto: Cuando el producto o servicio este gravado
                con algún impuesto se debe indicar cada uno de ellos.
            :ivar impuesto_neto: Impuesto Neto
            :ivar monto_total_linea: Existe dos maneras de obtener el
                resultado del campo: -       Cuando no existe
                exoneración, se obtiene de la sumatoria de los campos
                “subtotal”, “monto del impuesto” . -       Cuando posee
                una exoneración, se obtiene de la sumatoria de los
                campos “Subtotal”, “Impuesto Neto”.
            """

            numero_linea: Optional[int] = field(
                default=None,
                metadata={
                    "name": "NumeroLinea",
                    "type": "Element",
                    "required": True,
                },
            )
            codigo: Optional[str] = field(
                default=None,
                metadata={
                    "name": "Codigo",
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
                    "max_length": 200,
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
            base_imponible: Optional[Decimal] = field(
                default=None,
                metadata={
                    "name": "BaseImponible",
                    "type": "Element",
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
                },
            )
            impuesto_neto: Optional[Decimal] = field(
                default=None,
                metadata={
                    "name": "ImpuestoNeto",
                    "type": "Element",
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
    class ResumenFactura:
        """
        :ivar codigo_tipo_moneda:
        :ivar total_serv_gravados: Total de los servicios gravados con
            IV
        :ivar total_serv_exentos: Total de los servicios exentos de IV
        :ivar total_serv_exonerado: Total servicios exonerados del IVA
        :ivar total_mercancias_gravadas: Total mercancias gravadas con
            IV
        :ivar total_mercancias_exentas: Total mercancias exentas de IV
        :ivar total_merc_exonerada: Total mercancías exoneradas del IVA
        :ivar total_gravado: Total gravado. se obtiene de la suma del
            total servicios gravados con IV + total mercancias gravadas
            con IV
        :ivar total_exento: Total Exento, se obtiene de la suma de los
            campos total servicios exentos IV mas total mercancias
            exentas IV
        :ivar total_exonerado: Se obtiene de la suma de los campos
            “total servicios exonerados de IVA” mas “total de mercancías
            exoneradas del IVA”.
        :ivar total_venta: Se obtiene de la sumatoria de los campos
            “total gravado”, “total exento” y “Total Exonerado”.
        :ivar total_descuentos: Se obtiene de la suma de todos los campo
            de monto de descuento concedido
        :ivar total_venta_neta: Se obtiene de la resta de los campos
            total venta menos total descuento
        :ivar total_impuesto: Se obtiene de la suma de todos campos
            monto del impuesto
        :ivar total_ivadevuelto: IVA Devuelto
        :ivar total_otros_cargos: Total Otros Cargos
        :ivar total_comprobante: Se obtiene de la suma de los campos
            “total venta neta”, “monto total del impuesto” y “total
            otros cargos” menos “total IVA devuelto”, en caso de contar
            con dichos campos.
        """

        codigo_tipo_moneda: Optional[CodigoMonedaType] = field(
            default=None,
            metadata={
                "name": "CodigoTipoMoneda",
                "type": "Element",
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
    class InformacionReferencia:
        """
        :ivar tipo_doc: Tipo de documento de referencia. 01 Factura
            electrónica, 02 Nota de débito electrónica, 03 nota de
            crédito electrónica, 04 Tiquete electrónico, 05 Nota de
            despacho, 06 Contrato, 07 Procedimiento, 08 Comprobante
            emitido en contigencia, 09 Devoluicion mercaderia, 10
            Sustituye factura rechazada poir Ministerio de Hacienda, 11
            Sustituye factura rechazada por el receptor del comprobante,
            12 Sustituye factura de exportacion, 13 facturacion mes
            vencido, 99 otros
        :ivar numero: Número de documento de referencia
        :ivar fecha_emision: Fecha y hora de emisión del documento de
            referencia
        :ivar codigo: Código de referencia. 01 Anula documento de
            referencia, 02 Corrige monto, 04 Referencia a otro
            documento, 05 Sustituye comprobante provisional por
            contigencia, 99 Otros
        :ivar razon: Razón de referencia
        """

        tipo_doc: Optional[InformacionReferenciaTipoDoc] = field(
            default=None,
            metadata={
                "name": "TipoDoc",
                "type": "Element",
                "required": True,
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
        fecha_emision: Optional[XmlDateTime] = field(
            default=None,
            metadata={
                "name": "FechaEmision",
                "type": "Element",
                "required": True,
            },
        )
        codigo: Optional[InformacionReferenciaCodigo] = field(
            default=None,
            metadata={
                "name": "Codigo",
                "type": "Element",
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
        :ivar otro_texto: Elemento opcional que se puede utilizar la
            almacenar texto.
        :ivar otro_contenido: Elemento opcional que se puede utilizar
            para almacenar contenido estructurado.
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
            :ivar other_element:
            :ivar codigo: Código opcional para facilitar la
                identificación del elemento.
            """

            other_element: Optional[object] = field(
                default=None,
                metadata={
                    "type": "Wildcard",
                    "namespace": "##other",
                },
            )
            codigo: Optional[str] = field(
                default=None,
                metadata={
                    "type": "Attribute",
                },
            )
