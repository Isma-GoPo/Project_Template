"""This module introduces the constants for the program

Constants:
...
"""
import numpy as np
import math
from typing import Any
#from icecream import ic

# My modules
from settings import SETTINGS

# --- SETTING CONSTANTS ---
# Force constant type (for avoiding errors)
# Use type hints because they are used in the rest of the programm

TEMPLATE_PROPERTY: int = int( SETTINGS["template"]["property"] )

PROPERTY: int = int( SETTINGS["property"] )

DERIVATE_PROPERTY: float = float(PROPERTY)/1000 # For example