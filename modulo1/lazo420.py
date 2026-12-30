"""Utilidades de validación, escalado y diagnóstico para lazos 4–20 mA."""


def validar_corriente(ma: float) -> float:
    """Valida que la lectura sea numérica y esté en un rango físico plausible."""
    if isinstance(ma, bool) or not isinstance(ma, (int, float)):
        raise TypeError("La corriente debe ser un número (int o float).")
    if ma < 0.0 or ma > 25.0:
        raise ValueError(f"Lectura físicamente inválida: {ma} mA")
    return float(ma)


def ma_a_porcentaje(ma: float) -> float:
    """Convierte una lectura de 4–20 mA a porcentaje (0–100 %)."""
    valor = validar_corriente(ma)
    return ((valor - 4.0) / 16.0) * 100.0


def clasificar_lectura(ma: float) -> str:
    """Clasifica el estado operativo de una lectura en el lazo 4–20 mA."""
    valor = validar_corriente(ma)
    if valor < 4.0:
        return "FALLA: Lazo abierto / bajo rango"
    elif valor > 20.0:
        return "FALLA: Sobrecorriente / fuera de rango"
    return "OK"
