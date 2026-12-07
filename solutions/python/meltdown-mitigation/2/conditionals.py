"""Functions to prevent a nuclear meltdown."""

type Number = int | float


def is_criticality_balanced(temperature: Number, neutrons_emitted: Number) -> bool:
    """Verify criticality is balanced."""
    return temperature < 800 and neutrons_emitted > 500 and temperature * neutrons_emitted < 500000


def reactor_efficiency(voltage: Number, current: Number, theoretical_max_power: Number) -> str:
    """Assess reactor efficiency zone."""
    percentage_efficiency = (voltage * current / theoretical_max_power) * 100
    if percentage_efficiency >= 80:
        band = 'green'
    elif percentage_efficiency >= 60:
        band = 'orange'
    elif percentage_efficiency >= 30:
        band = 'red'
    else:
        band = 'black'
    return band


def fail_safe(temperature: Number, neutrons_produced_per_second: Number, threshold: Number) -> str:
    """Assess and return status code for the reactor."""
    reactor = temperature * neutrons_produced_per_second
    if reactor < threshold * 0.9:
        status = 'LOW'
    elif threshold * 0.9 <= reactor <= threshold * 1.1:
        status = 'NORMAL'
    else:
        status = 'DANGER'
    return status
