"""Extractor de precios diarios de Yahoo Finance.

Desde la terminal, con las emisoras de la clase y los últimos cinco años:
    python descargar_precios.py
    python descargar_precios.py --inicio 2020-12-01 --fin 2025-12-02
    python descargar_precios.py --emisoras WALMEX.MX CEMEXCPO.MX --salida mis_precios.csv.gz

Requiere `yfinance` (pip install yfinance), que no es un producto oficial de Yahoo: si Yahoo
cambia su página puede dejar de funcionar; se arregla con `pip install -U yfinance`.
Los precios son para uso personal y educativo.

El archivo de clase se generó el 28 de diciembre de 2026 con:
    python descargar_precios.py --inicio 2021-12-27 --fin 2026-12-25 --salida precios_5y.xlsx
"""
import argparse
import logging
from pathlib import Path
import pandas as pd

AQUI = Path(__file__).resolve().parent


def emisoras_de_clase():
    """Claves de Yahoo de la descarga de 2025 (.MX = Bolsa Mexicana), incluidas las que ya no existen."""
    return sorted(pd.read_csv(AQUI / 'precios_descarga_2025.csv.gz', usecols=['Ticker'])['Ticker'].unique())


def descarga(emisoras, inicio, fin=None, ajustar=True):
    """Devuelve (tabla larga, emisoras sin datos).

    fin     no se incluye en la muestra; None = hasta ayer, porque el día en curso puede estar incompleto.
    ajustar True corrige los precios por dividendos y divisiones de acciones (splits).
    """
    import yfinance as yf
    logging.getLogger('yfinance').setLevel(logging.CRITICAL)   # las emisoras sin datos se devuelven aparte
    fin = fin or str(pd.Timestamp.today().date())
    ancho = yf.download(list(emisoras), start=inicio, end=fin, auto_adjust=ajustar,
                        group_by='column', threads=4, progress=False)
    if ancho.empty:
        raise ConnectionError('Yahoo no devolvió datos: revise su conexión o actualice yfinance.')
    largo = ancho.stack(level='Ticker', future_stack=True).reset_index()
    largo['Date'] = pd.to_datetime(largo['Date']).dt.tz_localize(None)
    largo = largo.dropna(subset=['Close'])
    # Fechas con menos de la mitad de las emisoras habituales: registros sueltos, no días de operación
    por_dia = largo.groupby('Date')['Ticker'].size()
    largo = largo[largo['Date'].isin(por_dia[por_dia >= por_dia.median() / 2].index)]
    columnas = ['Ticker', 'Date', 'Open', 'High', 'Low', 'Close', 'Volume']
    largo = largo[columnas].sort_values(['Ticker', 'Date']).reset_index(drop=True)
    largo.columns.name = None
    return largo, sorted(set(emisoras) - set(largo['Ticker']))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description='Descarga precios diarios de Yahoo Finance.')
    p.add_argument('--emisoras', nargs='+', help='claves de Yahoo; si se omite, las de la clase')
    p.add_argument('--inicio', default=str((pd.Timestamp.today() - pd.DateOffset(years=5)).date()))
    p.add_argument('--fin', default=None, help='primer día que NO se incluye')
    p.add_argument('--salida', default=str(AQUI / 'precios_actualizados.csv.gz'))
    a = p.parse_args()
    datos, faltan = descarga(a.emisoras or emisoras_de_clase(), a.inicio, a.fin)
    if a.salida.endswith('.xlsx'):
        datos.to_excel(a.salida, index=False)
    else:
        datos.to_csv(a.salida, index=False)
    print(f'{len(datos):,} renglones, {datos.Ticker.nunique()} emisoras, '
          f'{datos.Date.min():%Y-%m-%d} a {datos.Date.max():%Y-%m-%d} -> {a.salida}')
    if faltan:
        print('Sin datos en Yahoo:', ', '.join(faltan))
