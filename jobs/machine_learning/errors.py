"""Known model-specific data sufficiency conditions, not pipeline errors."""

class InsufficientDataError(ValueError):
    """A model cannot be fitted reliably with the reviewed data."""
