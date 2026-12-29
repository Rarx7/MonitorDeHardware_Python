from hwmonitor.collectors.powershell import query_powershell

QUERY = (
    "Get-CimInstance Win32_PhysicalMemory | "
    "Select-Object Manufacturer, PartNumber, Speed, ConfiguredClockSpeed, Capacity"
)


def read_memory_modules() -> list[dict]:
    return query_powershell(QUERY)