def calculate_molarity(moles, volume_liters):
    """Calculate molarity given moles and volume"""
    if volume_liters == 0:
        raise ValueError("Volume cannot be zero")
    return moles / volume_liters

# Example
print(calculate_molarity(0.5, 2.0))  # Output: 0.25 M
