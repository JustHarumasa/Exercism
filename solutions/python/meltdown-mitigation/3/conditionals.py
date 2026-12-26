"""Functions to prevent a nuclear meltdown."""


def is_criticality_balanced(temperature: int, neutrons_emitted: int) -> bool:
    """Verify criticality is balanced."""
    return temperature < 800 and neutrons_emitted > 500 and temperature * neutrons_emitted < 500000


def reactor_efficiency(voltage: int, current: int, theoretical_max_power: int) -> str:
    """Assess reactor efficiency zone."""
    percentage_efficiency = voltage * current / theoretical_max_power * 100
    if percentage_efficiency >= 80:
        return 'green'
    elif percentage_efficiency >= 60:
        return 'orange'
    elif percentage_efficiency >= 30:
        return 'red'
    else:
        return 'black'


def fail_safe(temperature: int, neutrons_produced_per_second: int, threshold: int) -> str:
    """Assess and return status code for the reactor."""
    reactor = temperature * neutrons_produced_per_second / threshold
    if reactor < 0.9:
        return 'LOW'
    elif reactor <= 1.1:
        return 'NORMAL'
    else:
        return 'DANGER'
