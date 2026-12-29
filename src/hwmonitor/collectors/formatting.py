def format_bytes(size: int) -> str:
    """Convierte bytes a GB en base 1024, como los muestra Windows."""
    return f"{size / 1024**3:.1f} GB"