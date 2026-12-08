"""Basic HVAC heating-load estimation for a room."""


def estimate_heating_load(area_m2: float, height_m: float, heat_loss_w_m2: float) -> float:
    """Estimate heating demand from room area, height, and specific heat loss."""
    if area_m2 <= 0 or height_m <= 0 or heat_loss_w_m2 < 0:
        raise ValueError("Area and height must be positive; heat loss cannot be negative")

    volume_m3 = area_m2 * height_m
    return volume_m3 * heat_loss_w_m2


def main() -> None:
    load = estimate_heating_load(
        area_m2=25.0,
        height_m=2.8,
        heat_loss_w_m2=20.0,
    )
    print(f"Estimated heating load: {load:.0f} W")


if __name__ == "__main__":
    main()
