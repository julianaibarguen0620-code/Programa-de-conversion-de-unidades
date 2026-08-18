"""
==================================================================
 PROGRAMA DE CÁLCULO DE ERRORES
==================================================================
Calcula, para cualquier cantidad de conjuntos de datos y de
cualquier magnitud física (longitud, masa, tiempo, voltaje, etc.):

    - Valor promedio (media aritmética)
    - Desviación estándar (muestral)
    - Error relativo         (dispersión respecto a la media)
    - Error porcentual       (el anterior expresado en %)

==================================================================
"""

import statistics
import csv
import os
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class ConjuntoDatos:
    """Representa una serie de mediciones de una misma magnitud."""
    nombre: str
    valores: List[float]
    unidad: str = ""
    valor_referencia: Optional[float] = None  

    def __post_init__(self):
        if len(self.valores) < 1:
            raise ValueError(f"El conjunto '{self.nombre}' no contiene datos.")


@dataclass
class ResultadoError:
    """Resultados calculados para un conjunto de datos."""
    nombre: str
    unidad: str
    n: int
    promedio: float
    desviacion_estandar: float
    error_relativo: float
    error_porcentual: float
    valor_referencia: Optional[float] = None
    error_relativo_ref: Optional[float] = None
    error_porcentual_ref: Optional[float] = None




def calcular_estadisticas(conjunto: ConjuntoDatos) -> ResultadoError:
    """Calcula promedio, desviación estándar, error relativo y porcentual."""
    valores = conjunto.valores
    n = len(valores)

    promedio = statistics.fmean(valores)

    # Desviación estándar muestral (n-1). Con un solo dato no se puede calcular.
    desviacion = statistics.stdev(valores) if n > 1 else 0.0

    # Error relativo/porcentual 
    error_relativo = (desviacion / promedio) if promedio != 0 else float("nan")
    error_porcentual = error_relativo * 100

    resultado = ResultadoError(
        nombre=conjunto.nombre,
        unidad=conjunto.unidad,
        n=n,
        promedio=promedio,
        desviacion_estandar=desviacion,
        error_relativo=error_relativo,
        error_porcentual=error_porcentual,
        valor_referencia=conjunto.valor_referencia,
    )


    if conjunto.valor_referencia is not None:
        vr = conjunto.valor_referencia
        error_abs = abs(promedio - vr)
        resultado.error_relativo_ref = (error_abs / vr) if vr != 0 else float("nan")
        resultado.error_porcentual_ref = resultado.error_relativo_ref * 100

    return resultado


def procesar_conjuntos(conjuntos: List[ConjuntoDatos]) -> List[ResultadoError]:
    """Procesa cualquier cantidad de conjuntos de datos."""
    return [calcular_estadisticas(c) for c in conjuntos]



def formatear_numero(valor: float, decimales: int = 4) -> str:
    if valor != valor:  # NaN
        return "N/A"
    return f"{valor:,.{decimales}f}"


def imprimir_resultados(resultados: List[ResultadoError]) -> None:
    linea = "=" * 78
    for r in resultados:
        print(linea)
        print(f" CONJUNTO: {r.nombre}   (n = {r.n} datos, unidad: {r.unidad or '—'})")
        print(linea)
        print(f"  Valor promedio           : {formatear_numero(r.promedio)} {r.unidad}")
        print(f"  Desviación estándar      : {formatear_numero(r.desviacion_estandar)} {r.unidad}")
        print(f"  Error relativo           : {formatear_numero(r.error_relativo, 5)}")
        print(f"  Error porcentual         : {formatear_numero(r.error_porcentual, 2)} %")

        if r.valor_referencia is not None:
            print("  --- Comparación con valor de referencia ---")
            print(f"  Valor de referencia      : {formatear_numero(r.valor_referencia)} {r.unidad}")
            print(f"  Error relativo (ref.)    : {formatear_numero(r.error_relativo_ref, 5)}")
            print(f"  Error porcentual (ref.)  : {formatear_numero(r.error_porcentual_ref, 2)} %")
        print()


def exportar_csv(resultados: List[ResultadoError], ruta: str = "resultados_errores.csv") -> None:
    """Guarda los resultados en un archivo CSV para reportes/laboratorio."""
    campos = [
        "Conjunto", "Unidad", "n", "Promedio", "Desviacion_estandar",
        "Error_relativo", "Error_porcentual",
        "Valor_referencia", "Error_relativo_ref", "Error_porcentual_ref",
    ]
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(campos)
        for r in resultados:
            writer.writerow([
                r.nombre, r.unidad, r.n,
                round(r.promedio, 6), round(r.desviacion_estandar, 6),
                round(r.error_relativo, 6) if r.error_relativo == r.error_relativo else "N/A",
                round(r.error_porcentual, 4) if r.error_porcentual == r.error_porcentual else "N/A",
                r.valor_referencia if r.valor_referencia is not None else "",
                round(r.error_relativo_ref, 6) if r.error_relativo_ref is not None else "",
                round(r.error_porcentual_ref, 4) if r.error_porcentual_ref is not None else "",
            ])
    print(f"Resultados exportados a: {os.path.abspath(ruta)}")




def importar_csv(ruta: str) -> List[ConjuntoDatos]:
    
    conjuntos = []
    with open(ruta, newline="", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            nombre = fila["Nombre"].strip()
            unidad = fila.get("Unidad", "").strip()
            ref_txt = fila.get("Valor_referencia", "").strip()
            valor_referencia = float(ref_txt) if ref_txt else None

            valores_txt = fila["Valores"].replace(";", " ")
            valores = [float(v) for v in valores_txt.split()]

            conjuntos.append(ConjuntoDatos(
                nombre=nombre, valores=valores, unidad=unidad,
                valor_referencia=valor_referencia,
            ))
    return conjuntos




def leer_valores(texto: str) -> List[float]:
   
    texto = texto.strip()
    for sep in [";", ","]:
        texto = texto.replace(sep, " ")
    partes = [p for p in texto.split() if p]
    valores = []
    for p in partes:
        # admite coma decimal si el usuario la usó en vez de punto
        p = p.replace(",", ".") if p.count(".") == 0 and p.count(",") == 1 else p
        valores.append(float(p))
    return valores


def capturar_conjunto_por_teclado(indice: int) -> ConjuntoDatos:
    print(f"\n--- Conjunto de datos #{indice} ---")
    nombre = input("Nombre de la magnitud (ej. Longitud, Voltaje, Masa): ").strip() or f"Conjunto {indice}"
    unidad = input("Unidad de medida (ej. cm, V, g) [Enter si no aplica]: ").strip()

    ref_txt = input("Valor de referencia/teórico (Enter si no aplica): ").strip()
    valor_referencia = float(ref_txt.replace(",", ".")) if ref_txt else None

    valores_txt = input("Valores ingresados, separados por coma o espacio: ")
    valores = leer_valores(valores_txt)

    return ConjuntoDatos(nombre=nombre, valores=valores, unidad=unidad,
                          valor_referencia=valor_referencia)


def modo_interactivo() -> List[ConjuntoDatos]:
    print("=" * 78)
    print(" PROGRAMA DE CÁLCULO DE ERRORES - Entrada de datos")
    print("=" * 78)
    try:
        cantidad = int(input("¿Cuántos conjuntos de datos desea procesar?: "))
    except ValueError:
        cantidad = 1

    conjuntos = []
    for i in range(1, cantidad + 1):
        conjuntos.append(capturar_conjunto_por_teclado(i))
    return conjuntos



def main():
    print("=" * 78)
    print(" PROGRAMA DE CÁLCULO DE ERRORES")
    print("=" * 78)
    print("¿Cómo desea ingresar los datos?")
    print("  1) Escribirlos manualmente")
    print("  2) Importarlos desde un archivo CSV")
    opcion = input("Seleccione una opción (1/2): ").strip()

    if opcion == "2":
        ruta = input("Ruta del archivo CSV a importar: ").strip()
        try:
            conjuntos = importar_csv(ruta)
        except FileNotFoundError:
            print(f"No se encontró el archivo '{ruta}'.")
            return
    else:
        conjuntos = modo_interactivo()

    resultados = procesar_conjuntos(conjuntos)
    print()
    imprimir_resultados(resultados)

    exportar = input("¿Desea exportar los resultados a un archivo CSV? (s/n): ").strip().lower()
    if exportar == "s":
        exportar_csv(resultados)


if __name__ == "__main__":
    main()
